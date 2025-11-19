"""
Configuration module for Blog Auto Posting System
환경변수 및 프로젝트 설정을 관리합니다.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

class Config:
    """프로젝트 전역 설정 클래스"""

    # API Keys
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    XAI_API_KEY = os.getenv("XAI_API_KEY")

    # Project Paths
    BASE_DIR = Path(__file__).parent
    PROMPT_FILE = BASE_DIR / "wright_blog.md"
    OUTPUT_DIR = BASE_DIR / "output"
    IMAGE_DIR = OUTPUT_DIR / "images"
    POST_DIR = OUTPUT_DIR / "posts"

    # Model Settings
    CLAUDE_MODEL = "claude-haiku-4-5-20251001"
    GROK_MODEL = "grok-2-image-1212"

    # Image Generation Settings
    NUM_IMAGES = 2
    IMAGE_SIZE = "1024x1024"

    # Content Settings
    OUTPUT_FORMAT = "markdown"  # or "html"

    @classmethod
    def validate(cls):
        """필수 설정값 검증"""
        if not cls.ANTHROPIC_API_KEY or cls.ANTHROPIC_API_KEY == "your_anthropic_api_key_here":
            raise ValueError("ANTHROPIC_API_KEY가 설정되지 않았습니다. .env 파일을 확인하세요.")

        if not cls.XAI_API_KEY or cls.XAI_API_KEY == "your_xai_api_key_here":
            raise ValueError("XAI_API_KEY가 설정되지 않았습니다. .env 파일을 확인하세요.")

        if not cls.PROMPT_FILE.exists():
            raise FileNotFoundError(f"프롬프트 파일을 찾을 수 없습니다: {cls.PROMPT_FILE}")

        # 출력 디렉토리 생성
        cls.IMAGE_DIR.mkdir(parents=True, exist_ok=True)
        cls.POST_DIR.mkdir(parents=True, exist_ok=True)

        return True

# 모듈 로드 시 설정값 출력 (디버깅용)
if __name__ == "__main__":
    print("=== Configuration ===")
    print(f"Base Directory: {Config.BASE_DIR}")
    print(f"Prompt File: {Config.PROMPT_FILE}")
    print(f"Image Directory: {Config.IMAGE_DIR}")
    print(f"Post Directory: {Config.POST_DIR}")
    print(f"Claude Model: {Config.CLAUDE_MODEL}")
    print(f"Grok Model: {Config.GROK_MODEL}")
    print(f"API Keys Loaded: {bool(Config.ANTHROPIC_API_KEY and Config.XAI_API_KEY)}")
