# 14_Agent

LLM으로 에이전트와 RAG, 음성 처리 앱을 만들어 본 실습 모음입니다.

## 목차
| 번호 | 주제 |
|---|---|
| 1 | AI 에이전트 기초 |
| 2 | Retriever (검색 기반 응답) |
| 3 | SQL을 작성하는 RAG (샘플 DB: Chinook) |
| 4 | FastAPI / Gradio로 서비스 만들기 (`4_fastapi.py`, `4_gradio.py`) |
| 5 | ASR (음성 인식) |
| 6 | 멀티에이전트 (결과: `multi_agent_outputs/`) |
| 7 | pyannote 화자 분리 |

## 미니 프로젝트
- **PDF 문서 질의응답** — AI 리포트 PDF를 벡터 DB에 넣고 검색해 답하는 RAG
- **회의 녹음 처리** — 음성 인식 + 화자 분리 후 `meetings.db`에 저장 (`asr.py`, `db.py`)
- **멀티에이전트 산출물** — 에이전트들이 만든 요구사항·설계·코드·리뷰 문서(`output/`), 여행 추천 리포트

## 실행
API 키와 토큰(`OPENAI_API_KEY`, `HF_TOKEN` 등)은 환경변수로 설정합니다. 코드나 노트북에 직접 적지 마세요.

## 참고
`chroma_*` 벡터 DB, 녹음 파일(`*.wav`), 샘플 PDF는 실행하면 다시 만들 수 있으므로 저장소에서 제외하는 것을 권장합니다.
