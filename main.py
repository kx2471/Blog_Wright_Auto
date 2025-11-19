"""
Blog Auto Posting System - Main Entry Point
블로그 글 작성부터 이미지 생성, 콘텐츠 병합까지 전체 워크플로우를 실행합니다.
"""
import sys
import io
from pathlib import Path
from datetime import datetime
from config import Config
from modules import ContentGenerator, ImageGenerator, ContentAssembler

# Windows 콘솔 UTF-8 인코딩 설정
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def print_banner():
    """프로그램 시작 배너 출력"""
    print("=" * 60)
    print("   AI 기반 블로그 자동 포스팅 시스템")
    print("   Blog Auto Posting System")
    print("=" * 60)
    print()


def print_section(title: str):
    """섹션 제목 출력"""
    print(f"\n{'─' * 60}")
    print(f"  {title}")
    print(f"{'─' * 60}")


def main():
    """메인 실행 함수"""
    try:
        print_banner()

        # Step 0: 설정 검증
        print_section("Step 0: 환경 설정 검증")
        Config.validate()
        print("✓ 환경 설정 검증 완료")
        print(f"  - 프롬프트 파일: {Config.PROMPT_FILE}")
        print(f"  - 출력 디렉토리: {Config.OUTPUT_DIR}")
        print(f"  - Claude 모델: {Config.CLAUDE_MODEL}")
        print(f"  - Grok 모델: {Config.GROK_MODEL}")

        # Step 1: 글 작성 (Content Generation)
        print_section("Step 1: 블로그 콘텐츠 생성")
        content_generator = ContentGenerator()

        # 프롬프트 로드
        prompt = content_generator.load_prompt()
        print(f"  프롬프트 길이: {len(prompt)} 문자")

        # 콘텐츠 생성
        blog_content = content_generator.generate_content(prompt)

        # 생성된 콘텐츠 미리보기
        preview_length = min(200, len(blog_content))
        print(f"\n  생성된 콘텐츠 미리보기:")
        print(f"  {'-' * 56}")
        print(f"  {blog_content[:preview_length]}...")
        print(f"  {'-' * 56}")

        # Step 2: 이미지 생성 (Image Generation)
        print_section("Step 2: 이미지 생성")
        image_generator = ImageGenerator()

        # 이미지 프롬프트 추출 및 이미지 생성
        generated_images = image_generator.process(blog_content)

        if not generated_images:
            print("⚠️  생성된 이미지가 없습니다. 이미지 없이 계속 진행합니다.")
        else:
            print(f"\n✓ 총 {len(generated_images)}개의 이미지가 생성되었습니다:")
            for idx, (prompt, path) in enumerate(generated_images, 1):
                print(f"  {idx}. {path.name}")

        # Step 3: 콘텐츠 병합 (Content Assembly)
        print_section("Step 3: 콘텐츠 조립")
        content_assembler = ContentAssembler(output_format=Config.OUTPUT_FORMAT)

        # 텍스트와 이미지 병합
        final_content = content_assembler.assemble(blog_content, generated_images)

        # 최종 콘텐츠 저장
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ext = "md" if Config.OUTPUT_FORMAT == "markdown" else "html"
        final_filename = f"blog_post_{timestamp}.{ext}"

        saved_path = content_assembler.save(final_content, final_filename)

        # 완료 메시지
        print_section("완료")
        print("✓ 모든 작업이 성공적으로 완료되었습니다!")
        print(f"\n📄 최종 블로그 포스트:")
        print(f"   {saved_path}")
        print(f"\n🖼️  생성된 이미지:")
        if generated_images:
            for idx, (_, path) in enumerate(generated_images, 1):
                print(f"   {idx}. {path}")
        else:
            print("   없음")

        print(f"\n💡 다음 단계:")
        print(f"   1. 생성된 포스트를 확인하세요: {saved_path}")
        print(f"   2. 필요시 내용을 수정하세요")
        print(f"   3. Playwright를 이용한 자동 업로드는 추후 구현 예정입니다")

        print("\n" + "=" * 60)

        return 0

    except FileNotFoundError as e:
        print(f"\n❌ 파일을 찾을 수 없습니다: {str(e)}")
        return 1

    except ValueError as e:
        print(f"\n❌ 설정 오류: {str(e)}")
        print("\n💡 해결 방법:")
        print("   1. .env 파일에 올바른 API 키를 입력하세요")
        print("   2. .env.example 파일을 참고하세요")
        return 1

    except Exception as e:
        print(f"\n❌ 오류 발생: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
