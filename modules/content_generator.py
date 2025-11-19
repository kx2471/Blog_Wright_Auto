"""
Content Generator Module
Claude API를 사용하여 블로그 콘텐츠를 생성합니다.
"""
import anthropic
from pathlib import Path
from config import Config


class ContentGenerator:
    """Claude API를 사용한 블로그 콘텐츠 생성 클래스"""

    def __init__(self):
        """ContentGenerator 초기화"""
        self.client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)
        self.model = Config.CLAUDE_MODEL

    def load_prompt(self, prompt_file: Path = None) -> str:
        """
        프롬프트 파일을 로드합니다.

        Args:
            prompt_file: 프롬프트 파일 경로 (기본값: Config.PROMPT_FILE)

        Returns:
            str: 로드된 프롬프트 텍스트
        """
        if prompt_file is None:
            prompt_file = Config.PROMPT_FILE

        try:
            with open(prompt_file, 'r', encoding='utf-8') as f:
                prompt_content = f.read()
            print(f"✓ 프롬프트 파일 로드 완료: {prompt_file}")
            return prompt_content
        except FileNotFoundError:
            raise FileNotFoundError(f"프롬프트 파일을 찾을 수 없습니다: {prompt_file}")
        except Exception as e:
            raise Exception(f"프롬프트 파일 로드 중 오류 발생: {str(e)}")

    def generate_content(self, prompt: str = None) -> str:
        """
        Claude API를 사용하여 블로그 콘텐츠를 생성합니다.

        Args:
            prompt: 사용자 프롬프트 (None일 경우 파일에서 로드)

        Returns:
            str: 생성된 블로그 콘텐츠
        """
        # 프롬프트가 제공되지 않으면 파일에서 로드
        if prompt is None:
            prompt = self.load_prompt()

        try:
            print(f"\n🤖 Claude API 호출 중... (Model: {self.model})")

            # Claude API 호출
            message = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            # 생성된 콘텐츠 추출
            generated_content = message.content[0].text

            print(f"✓ 콘텐츠 생성 완료 (길이: {len(generated_content)} 문자)")

            return generated_content

        except anthropic.APIError as e:
            raise Exception(f"Claude API 호출 중 오류 발생: {str(e)}")
        except Exception as e:
            raise Exception(f"콘텐츠 생성 중 예상치 못한 오류 발생: {str(e)}")

    def save_content(self, content: str, filename: str = "generated_content.txt") -> Path:
        """
        생성된 콘텐츠를 파일로 저장합니다.

        Args:
            content: 저장할 콘텐츠
            filename: 저장할 파일명

        Returns:
            Path: 저장된 파일 경로
        """
        output_path = Config.POST_DIR / filename

        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✓ 콘텐츠 저장 완료: {output_path}")
            return output_path
        except Exception as e:
            raise Exception(f"콘텐츠 저장 중 오류 발생: {str(e)}")


# 단독 실행 시 테스트
if __name__ == "__main__":
    print("=== Content Generator Test ===\n")

    try:
        # 설정 검증
        Config.validate()

        # ContentGenerator 인스턴스 생성
        generator = ContentGenerator()

        # 콘텐츠 생성
        content = generator.generate_content()

        # 결과 미리보기
        print("\n--- 생성된 콘텐츠 미리보기 ---")
        print(content[:500] + "..." if len(content) > 500 else content)

        # 파일 저장
        saved_path = generator.save_content(content, "test_content.txt")
        print(f"\n✓ 테스트 완료! 파일 저장 위치: {saved_path}")

    except Exception as e:
        print(f"❌ 오류 발생: {str(e)}")
