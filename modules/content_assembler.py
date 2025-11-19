"""
Content Assembler Module
생성된 텍스트와 이미지를 병합하여 최종 블로그 포스트를 생성합니다.
"""
import re
from pathlib import Path
from typing import List, Tuple
from datetime import datetime
from config import Config


class ContentAssembler:
    """텍스트와 이미지를 병합하여 최종 블로그 포스트를 생성하는 클래스"""

    def __init__(self, output_format: str = "markdown"):
        """
        ContentAssembler 초기화

        Args:
            output_format: 출력 형식 ("markdown" 또는 "html")
        """
        self.output_format = output_format.lower()

    def split_content_into_sections(self, content: str) -> List[str]:
        """
        콘텐츠를 섹션(문단)으로 분할합니다.

        Args:
            content: 블로그 콘텐츠

        Returns:
            List[str]: 분할된 섹션 리스트
        """
        # 빈 줄을 기준으로 문단 분리
        sections = []
        current_section = []

        for line in content.split('\n'):
            if line.strip() == '':
                if current_section:
                    sections.append('\n'.join(current_section))
                    current_section = []
            else:
                current_section.append(line)

        # 마지막 섹션 추가
        if current_section:
            sections.append('\n'.join(current_section))

        return sections

    def insert_images(self, sections: List[str], images: List[Tuple[str, Path]]) -> str:
        """
        섹션 사이에 이미지를 삽입합니다.

        Args:
            sections: 콘텐츠 섹션 리스트
            images: (프롬프트, 이미지 경로) 튜플 리스트

        Returns:
            str: 이미지가 삽입된 최종 콘텐츠
        """
        if not images:
            print("⚠️  삽입할 이미지가 없습니다.")
            return '\n\n'.join(sections)

        # 이미지를 삽입할 위치 계산
        num_sections = len(sections)
        num_images = len(images)

        # 이미지를 균등하게 배치
        if num_sections <= 2:
            # 섹션이 2개 이하면 모든 이미지를 끝에 추가
            positions = [num_sections] * num_images
        else:
            # 섹션 사이에 균등하게 배치
            interval = (num_sections - 1) / (num_images + 1)
            positions = [int(interval * (i + 1)) for i in range(num_images)]

        # 최종 콘텐츠 조립
        result = []
        image_idx = 0

        for section_idx, section in enumerate(sections):
            result.append(section)

            # 현재 위치에 이미지를 삽입해야 하는지 확인
            if image_idx < len(images) and section_idx + 1 in positions:
                prompt, image_path = images[image_idx]
                image_markdown = self._format_image(image_path, prompt)
                result.append(image_markdown)
                image_idx += 1

        # 삽입되지 않은 이미지가 있다면 끝에 추가
        while image_idx < len(images):
            prompt, image_path = images[image_idx]
            image_markdown = self._format_image(image_path, prompt)
            result.append(image_markdown)
            image_idx += 1

        return '\n\n'.join(result)

    def _format_image(self, image_path: Path, alt_text: str = "") -> str:
        """
        이미지를 지정된 형식으로 포맷팅합니다.

        Args:
            image_path: 이미지 파일 경로
            alt_text: 이미지 대체 텍스트

        Returns:
            str: 포맷팅된 이미지 코드
        """
        # 상대 경로 생성 (output 폴더 기준)
        relative_path = image_path.relative_to(Config.OUTPUT_DIR)

        if self.output_format == "markdown":
            return f"![{alt_text}]({relative_path})"
        elif self.output_format == "html":
            return f'<img src="{relative_path}" alt="{alt_text}" />'
        else:
            return f"![{alt_text}]({relative_path})"

    def assemble(self, content: str, images: List[Tuple[str, Path]]) -> str:
        """
        텍스트 콘텐츠와 이미지를 병합하여 최종 블로그 포스트를 생성합니다.

        Args:
            content: 블로그 텍스트 콘텐츠
            images: (프롬프트, 이미지 경로) 튜플 리스트

        Returns:
            str: 최종 조립된 블로그 포스트
        """
        print("\n📝 콘텐츠 조립 중...")

        # 섹션으로 분할
        sections = self.split_content_into_sections(content)
        print(f"   - 총 {len(sections)}개 섹션 감지")
        print(f"   - 삽입할 이미지: {len(images)}개")

        # 이미지 삽입
        final_content = self.insert_images(sections, images)

        print(f"✓ 콘텐츠 조립 완료")

        return final_content

    def save(self, content: str, filename: str = None) -> Path:
        """
        최종 콘텐츠를 파일로 저장합니다.

        Args:
            content: 저장할 콘텐츠
            filename: 파일명 (None일 경우 타임스탬프 사용)

        Returns:
            Path: 저장된 파일 경로
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            ext = "md" if self.output_format == "markdown" else "html"
            filename = f"blog_post_{timestamp}.{ext}"

        output_path = Config.POST_DIR / filename

        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✓ 최종 포스트 저장 완료: {output_path}")
            return output_path
        except Exception as e:
            raise Exception(f"파일 저장 중 오류 발생: {str(e)}")


# 단독 실행 시 테스트
if __name__ == "__main__":
    print("=== Content Assembler Test ===\n")

    try:
        # 테스트용 샘플 콘텐츠
        sample_content = """# AI와 기술의 미래

인공지능 기술은 우리의 일상을 빠르게 변화시키고 있습니다.

특히 자연어 처리 분야에서 놀라운 발전을 보이고 있습니다.
ChatGPT, Claude와 같은 대화형 AI는 이미 많은 사람들의 업무를 돕고 있습니다.

이미지 생성 기술도 급속도로 발전하고 있습니다.
텍스트만으로 원하는 이미지를 생성할 수 있게 되었습니다.

이러한 기술들은 콘텐츠 제작, 교육, 의료 등 다양한 분야에서 활용되고 있으며,
앞으로 더욱 발전할 것으로 기대됩니다."""

        # 테스트용 샘플 이미지 경로
        sample_images = [
            ("AI technology illustration", Config.IMAGE_DIR / "sample_1.png"),
            ("Future of AI", Config.IMAGE_DIR / "sample_2.png")
        ]

        # ContentAssembler 인스턴스 생성
        assembler = ContentAssembler(output_format="markdown")

        # 콘텐츠 조립
        final_content = assembler.assemble(sample_content, sample_images)

        # 결과 미리보기
        print("\n--- 조립된 콘텐츠 미리보기 ---")
        print(final_content)

        # 파일 저장
        saved_path = assembler.save(final_content, "test_assembled_post.md")
        print(f"\n✓ 테스트 완료! 파일 저장 위치: {saved_path}")

    except Exception as e:
        print(f"❌ 오류 발생: {str(e)}")
