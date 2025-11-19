# AI 기반 블로그 자동 포스팅 시스템

Python을 사용하여 블로그 글 작성부터 이미지 생성, 업로드 준비까지 자동화하는 프로젝트입니다.

## 주요 기능

- **Step 1**: Claude 3 Haiku를 사용한 블로그 콘텐츠 자동 생성
- **Step 2**: Grok API를 사용한 이미지 자동 생성 (2장)
- **Step 3**: 텍스트와 이미지를 병합하여 최종 블로그 포스트 생성
- **Step 4**: Playwright를 이용한 자동 업로드 (추후 구현 예정)

## 기술 스택

- **Language**: Python 3.x
- **Text Generation**: Anthropic API (Claude 3 Haiku)
- **Image Generation**: Grok API (xAI)
- **Automation**: Playwright (추후 구현 예정)
- **Environment**: `.env` 파일을 통한 API Key 관리

## 프로젝트 구조

```
blog_wright/
├── .env                          # API 키 설정 파일
├── .env.example                  # API 키 템플릿
├── requirements.txt              # Python 패키지 의존성
├── config.py                     # 프로젝트 설정 관리
├── main.py                       # 메인 실행 파일
├── wright_blog.md               # 블로그 작성 프롬프트
├── modules/                      # 핵심 모듈
│   ├── __init__.py
│   ├── content_generator.py     # 콘텐츠 생성 모듈
│   ├── image_generator.py       # 이미지 생성 모듈
│   └── content_assembler.py     # 콘텐츠 조립 모듈
└── output/                       # 출력 디렉토리
    ├── images/                   # 생성된 이미지
    └── posts/                    # 생성된 블로그 포스트
```

## 설치 및 설정

### 1. 저장소 클론 및 가상환경 설정

```bash
cd blog_wright
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 2. 패키지 설치

```bash
pip install -r requirements.txt
```

### 3. API 키 설정

`.env` 파일을 열고 API 키를 입력하세요:

```env
# Anthropic API Key (Claude)
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# xAI API Key (Grok)
XAI_API_KEY=your_xai_api_key_here
```

#### API 키 발급 방법

- **Anthropic API Key**: [Anthropic Console](https://console.anthropic.com/)에서 발급
- **xAI API Key**: [xAI Console](https://console.x.ai/)에서 발급

## 사용 방법

### 방법 1: 대화형 모드 (권장)

```bash
python main.py
```

실행하면 블로그 주제를 입력하라는 메시지가 표시됩니다:
```
📝 블로그 글을 작성할 주제나 제시어를 입력하세요:
   (예: 파이썬으로 웹 크롤링하는 방법, 건강한 아침 식사 레시피)

>>> 파이썬으로 웹 크롤링하는 방법
```

### 방법 2: 명령줄 인자 전달

```bash
# --topic 옵션 사용
python main.py --topic "파이썬으로 웹 크롤링하는 방법"

# -t 단축 옵션 사용
python main.py -t "건강한 아침 식사 레시피"
```

### 실행 결과

- `output/posts/` 폴더에 최종 블로그 포스트 생성 (Markdown)
- `output/images/` 폴더에 생성된 이미지 저장 (PNG)

### 개별 모듈 테스트

각 모듈을 독립적으로 테스트할 수 있습니다:

```bash
# 설정 확인
python config.py

# 콘텐츠 생성기 테스트
python modules/content_generator.py

# 이미지 생성기 테스트
python modules/image_generator.py

# 콘텐츠 조립기 테스트
python modules/content_assembler.py
```

## 워크플로우

1. **콘텐츠 생성**: `wright_blog.md`의 프롬프트를 기반으로 Claude가 블로그 글 작성
2. **프롬프트 추출**: 생성된 글을 분석하여 적절한 이미지 생성 프롬프트 2개 추출
3. **이미지 생성**: Grok API를 사용하여 2장의 이미지 생성 및 저장
4. **콘텐츠 조립**: 생성된 글의 적절한 위치에 이미지를 삽입하여 최종 포스트 생성
5. **저장**: `output/posts/` 폴더에 Markdown 또는 HTML 형식으로 저장

## 출력 형식

기본적으로 Markdown 형식으로 출력됩니다. `config.py`에서 다음과 같이 변경 가능:

```python
OUTPUT_FORMAT = "html"  # or "markdown"
```

## 주의사항

- API 사용에는 비용이 발생할 수 있습니다
- `.env` 파일은 절대 공개 저장소에 업로드하지 마세요
- 생성된 콘텐츠는 반드시 검토 후 사용하세요

## 추후 계획

- [ ] Playwright를 이용한 티스토리/네이버 블로그 자동 업로드
- [ ] 다양한 블로그 플랫폼 지원
- [ ] UI/웹 인터페이스 추가
- [ ] 이미지 개수 및 위치 커스터마이징
- [ ] 다양한 AI 모델 지원

## 라이선스

MIT License

## 문의

이슈나 문의사항은 GitHub Issues를 이용해주세요.
