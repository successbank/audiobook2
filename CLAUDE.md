# CLAUDE.md

이 파일은 Claude Code (claude.ai/code)가 이 저장소에서 작업할 때 참고하는 가이드입니다.

## 프로젝트 개요

Audiobook2는 MySQL 데이터베이스를 사용하는 Next.js 애플리케이션으로, Docker Compose로 컨테이너화되어 있습니다.

## 개발 명령어

## 개발팀 페르소나

1. 총괄 / 기획 책임자 (1명)
- 역할
- 프로젝트 방향·범위 정의
- “이 정도면 정상 추출이다”라는 품질 기준 설정
- 클라이언트/내부 요구사항 정리
- 산출물 정의 (TXT, JSON, DOCX, DB 등)
- 필요 역량
- 문서 구조 이해 (보고서, 공공문서, 매뉴얼)
- IT 기획 경험
- PDF/한글 문서 흐름 이해

2. 백엔드 개발자 – PDF 파서 담당 (1명)
- 역할
- PDF 유형 판별 로직 개발
- 텍스트형 vs 이미지형
- mcp-gp-pdf-reader 기반 텍스트 추출
- 페이지 단위 분리
- 추출 결과 구조화(JSON 등)
- 필요 기술
- Python
- PyMuPDF, pdfplumber
- 정규식(줄바꿈, 공백, 번호 보정)
- 파일 I/O

3. OCR·전처리 개발자 (1명)
- 역할
- 이미지형 PDF 처리
- OCR 파이프라인 구성
- PDF → 이미지
- 이미지 전처리(노이즈 제거, 이진화)
- 한글 OCR
- OCR 정확도 개선
- 필요 기술
- OpenCV
- Tesseract(kor)
- 이미지 처리 이해
- OCR 오류 패턴 파악 능력

4. 후처리·문서 정제 개발자 (1명)
- 역할
- 줄바꿈/단락 병합
- 머리말·꼬리말 제거
- 페이지 번호/문서번호 제거
- 표 텍스트 정렬 보정
- “사람이 읽을 수 있는 문서”로 가공
- 필요 기술
- Python
- 정규식
- 문서 편집 감각(한글 문서 경험 중요)

5. QA / 텍스트 검수 담당 
- 이 팀의 핵심 가치 포인트
- 👉 “정상적으로 추출됐는지”를 사람이 판단
- 역할
- 원본 PDF ↔ 추출 텍스트 비교
- 누락 / 오탈자 / 문단 깨짐 체크
- OCR 오류 패턴 기록
- “합격 / 재처리 / 개선 필요” 판정
- 인원 구성 추천
- 1명: 문서 이해형(기획·행정 문서 경험자)
- 1명: 단순 대조형(텍스트 비교 중심)

6. 자동화·운영 개발자 (0.5~1명)
- 역할
- 대량 PDF 배치 처리
- 로그 관리
- 에러 리포트 자동 생성
- UI 또는 CLI 도구 제작
- 필요 기술
- Python
- 간단한 웹(UI) or CLI

**`src/` 디렉토리에서:**
- `npm install` - 의존성 설치
- `npm run dev` - Next.js 개발 서버 시작 (포트 3000)
- `npm run build` - 프로덕션 빌드
- `npm run start` - 프로덕션 서버 실행

**저장소 루트에서:**
- `docker-compose up --build` - 앱 + MySQL + Adminer 빌드 및 시작

## 아키텍처

```
src/                    # Next.js 앱 (pages 라우터)
  pages/               # 라우트 파일 (예: index.js → /)
docker/                # 앱 컨테이너용 Dockerfile
docker-compose.yml     # 앱, MySQL 8.0, Adminer 서비스 정의
data/                  # PDF 및 텍스트 데이터 파일
backups/               # MySQL 백업 폴더 (호스트 마운트)
logs/                  # 런타임 로그
```

## 환경 설정

저장소 루트의 `.env` 파일:
- `PROJECT_NAME`, `WEB_PORT` (3000), `DB_PORT` (3306), `ADMINER_PORT` (8080)
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_ROOT_PASSWORD`

데이터베이스 URL 형식: `mysql://${DB_USER}:${DB_PASSWORD}@db:3306/${DB_NAME}`

## 코드 스타일

- JavaScript/React, 2칸 들여쓰기
- 소문자 파일/폴더명, 라우트 기반 네이밍
- 포매터/린터 미설정
