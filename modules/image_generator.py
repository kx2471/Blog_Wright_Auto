"""
Image Generator Module
Grok API를 사용하여 블로그에 사용할 이미지를 생성합니다.
"""
import anthropic
from openai import OpenAI
from pathlib import Path
from datetime import datetime
import requests
from typing import List, Tuple
from config import Config


class ImageGenerator:
    """Grok API를 사용한 이미지 생성 클래스"""

    def __init__(self):
        """ImageGenerator 초기화"""
        # Grok API 클라이언트 초기화 (OpenAI 호환)
        self.grok_client = OpenAI(
            api_key=Config.XAI_API_KEY,
            base_url="https://api.x.ai/v1"
        )

        # Claude 클라이언트 초기화 (이미지 프롬프트 생성용)
        self.claude_client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)

    def extract_image_prompts(self, blog_content: str) -> List[str]:
        """
        블로그 콘텐츠를 분석하여 이미지 생성 프롬프트를 추출합니다.

        Args:
            blog_content: 생성된 블로그 콘텐츠

        Returns:
            List[str]: 이미지 생성 프롬프트 리스트 (2개)
        """
        try:
            print(f"\n🔍 Claude를 사용하여 이미지 프롬프트 추출 중...")

            # Claude에게 이미지 프롬프트 생성 요청
            extraction_prompt = f"""
다음 블로그 글의 내용을 분석하여, 이 글에 어울리는 이미지를 생성하기 위한 프롬프트 2개를 추출해주세요.

요구사항:
1. 각 프롬프트는 블로그 글의 핵심 주제나 분위기를 잘 표현해야 합니다
2. 프롬프트는 영어로 작성되어야 합니다
3. 프롬프트는 구체적이고 시각적이어야 합니다
4. 각 프롬프트는 한 줄로 작성해주세요
5. 프롬프트만 출력하고 다른 설명은 포함하지 마세요

출력 형식:
PROMPT1: [첫 번째 이미지 프롬프트]
PROMPT2: [두 번째 이미지 프롬프트]

블로그 글:
{blog_content}
"""

            message = self.claude_client.messages.create(
                model=Config.CLAUDE_MODEL,
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": extraction_prompt
                    }
                ]
            )

            response_text = message.content[0].text

            # 프롬프트 파싱
            prompts = []
            for line in response_text.strip().split('\n'):
                if line.startswith('PROMPT1:') or line.startswith('PROMPT2:'):
                    prompt = line.split(':', 1)[1].strip()
                    prompts.append(prompt)

            # 2개의 프롬프트가 추출되지 않은 경우 기본값 사용
            if len(prompts) < 2:
                print("⚠️  프롬프트 추출 실패, 기본 프롬프트 사용")
                prompts = [
                    "A modern, minimalist illustration representing technology and innovation",
                    "A vibrant, engaging visual about digital content and communication"
                ]

            print(f"✓ 이미지 프롬프트 추출 완료:")
            for i, prompt in enumerate(prompts[:2], 1):
                print(f"  {i}. {prompt}")

            return prompts[:2]

        except Exception as e:
            print(f"⚠️  프롬프트 추출 중 오류 발생: {str(e)}")
            # 기본 프롬프트 반환
            return [
                "A modern, minimalist illustration representing technology and innovation",
                "A vibrant, engaging visual about digital content and communication"
            ]

    def generate_images(self, prompts: List[str]) -> List[Tuple[str, Path]]:
        """
        프롬프트를 사용하여 이미지를 생성하고 저장합니다.

        Args:
            prompts: 이미지 생성 프롬프트 리스트

        Returns:
            List[Tuple[str, Path]]: (프롬프트, 저장된 파일 경로) 튜플 리스트
        """
        results = []
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        for idx, prompt in enumerate(prompts, 1):
            try:
                print(f"\n🎨 이미지 {idx} 생성 중...")
                print(f"   프롬프트: {prompt}")

                # Grok API 호출하여 이미지 생성
                response = self.grok_client.images.generate(
                    model="grok-2-vision-1212",
                    prompt=prompt,
                    n=1,
                    size="1024x1024"
                )

                # 생성된 이미지 URL 가져오기
                image_url = response.data[0].url

                # 이미지 다운로드
                image_data = requests.get(image_url).content

                # 파일 저장
                filename = f"image_{timestamp}_{idx}.png"
                image_path = Config.IMAGE_DIR / filename

                with open(image_path, 'wb') as f:
                    f.write(image_data)

                print(f"✓ 이미지 저장 완료: {image_path}")

                results.append((prompt, image_path))

            except Exception as e:
                print(f"❌ 이미지 {idx} 생성 실패: {str(e)}")
                # 실패한 이미지는 결과에 포함하지 않음
                continue

        return results

    def process(self, blog_content: str) -> List[Tuple[str, Path]]:
        """
        블로그 콘텐츠를 받아 이미지 프롬프트를 추출하고 이미지를 생성합니다.

        Args:
            blog_content: 생성된 블로그 콘텐츠

        Returns:
            List[Tuple[str, Path]]: (프롬프트, 저장된 파일 경로) 튜플 리스트
        """
        # Step 1: 이미지 프롬프트 추출
        prompts = self.extract_image_prompts(blog_content)

        # Step 2: 이미지 생성 및 저장
        images = self.generate_images(prompts)

        return images


# 단독 실행 시 테스트
if __name__ == "__main__":
    print("=== Image Generator Test ===\n")

    try:
        # 설정 검증
        Config.validate()

        # 테스트용 샘플 콘텐츠
        sample_content = """
        # AI와 기술의 미래

        인공지능 기술은 우리의 일상을 빠르게 변화시키고 있습니다.
        특히 자연어 처리와 이미지 생성 분야에서 놀라운 발전을 보이고 있습니다.

        이러한 기술들은 콘텐츠 제작, 교육, 의료 등 다양한 분야에서 활용되고 있으며,
        앞으로 더욱 발전할 것으로 기대됩니다.
        """

        # ImageGenerator 인스턴스 생성
        generator = ImageGenerator()

        # 이미지 생성
        images = generator.process(sample_content)

        # 결과 출력
        print("\n=== 생성된 이미지 ===")
        for idx, (prompt, path) in enumerate(images, 1):
            print(f"{idx}. {path}")
            print(f"   프롬프트: {prompt}")

        print(f"\n✓ 테스트 완료! 총 {len(images)}개 이미지 생성됨")

    except Exception as e:
        print(f"❌ 오류 발생: {str(e)}")
