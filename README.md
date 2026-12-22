# AXCEL PARTNERS

나만의 AX 기업을 멀티에이전트로 구현하기 | 고태욱

## 프로젝트
인간 CEO와 7개 역할 에이전트가 스타트업 진단부터 투자검토, PoC, 성과관리까지 수행한다.

## 실행
Python 3.10 이상, 외부 패키지 불필요.

```bash
python main.py --mode demo
```

API 없이 규칙 기반 데모를 실행하고 outputs/final_report.md를 생성한다. 실제 LLM 협업은 아래 명령을 사용한다. API 키는 환경변수 OPENAI_API_KEY에 설정하며 GitHub에 올리지 않는다. OPENAI_MODEL로 모델 변경 가능. API 비용 발생 가능.

```bash
python main.py --mode live
```

Live 모드는 7회 순차 호출로 선행 결과를 전달한다. API 연결 테스트는 미실시. 데모는 실행 검증 완료.

## 구조
COMPANY.md 기업 설계 / AGENTS.md 운영 규칙 / agents/ 역할별 프롬프트 / workflows/ 협업 절차 / examples/ 가상 입력 / outputs/ 실행 결과 / main.py 실행기.

## GitHub 제출
새 저장소 AXCEL-PARTNERS를 생성하고 이 폴더 내부 파일 전체를 업로드한 뒤 저장소 URL을 제출한다. 실제 기업정보 및 API 키는 포함하지 않는다.
