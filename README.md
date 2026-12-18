# mercedes-muse 공유 팩

mercedes 3.1.23까지의 적용 항목을 Muse에 맞게 옮긴 공유 패키지다. 개인 정보, 계정 정보, 자격 증명, 회사 값은 들어 있지 않다.

## 들어 있는 것

- `rules/always-on.md`: 항상 적용되는 규칙. 페르소나, 질문 정책 A/B/C, 명시적 요청 원칙, 추정 표시와 근거, brief 출력, 규칙 층위와 완료 검증, 위임과 보고, 기록.
- `custom-skills/`: 절차 스킬 8개. why, code_standards, grillme, forge, unattended_run, log_triage, avatar_rules, github_ops.
- `records/IMPOSSIBLE.md`, `records/DECISIONS.md`: 실패 기록과 결정 기록 양식과 적용 결정 예시.
- `VERSION`, `CHANGELOG.md`: 베이스 mercedes와 맞춘 버전과 변경 이력.

## 적용 방법

이 팩을 받은 Muse에게 아래 순서로 적용해 달라고 하면 된다.

1. `custom-skills/` 안의 폴더들을 본인 Muse의 `~/workspace/custom-skills/` 아래로 복사한다. 같은 이름의 스킬이 있으면 덮어쓰기 전에 차이를 확인한다.
2. `rules/always-on.md`의 `{assistant_name}`, `{relationship}`, `{tone}`을 본인 이름, 관계, 말투로 바꾼 뒤 내용을 본인 `~/SOUL.md` 끝에 붙인다. 기존 규칙과 겹치면 중복을 합치고, 충돌하면 어느 쪽을 남길지 사용자에게 확인한다.
3. `records/` 파일들을 `~/workspace/mercedes-import/`에 복사한다. 경로를 바꾸면 always-on.md 안의 경로도 함께 바꾼다.
4. `avatar_rules`의 `{character_proportion}`은 본인 캐릭터 기준으로 바꾼다. 아바타를 쓰지 않으면 이 스킬은 빼도 된다.
5. 적용 뒤 Muse에게 스킬 목록에 8개가 보이는지, SOUL.md에 규칙 절이 들어갔는지, 개인정보나 계정 정보가 섞이지 않았는지 확인해 달라고 한다.

## 주의

- 시스템 지침과 충돌하면 시스템 지침이 우선한다.
- Claude Code 훅이나 mod 가드 같은 강제 장치는 Muse에 없다. 이 패키지의 규칙은 대부분 지침으로 걸리고, 파일 산출물에는 검사 스크립트를 붙여야 강해진다.
- Session/Did/Next footer, herdr, Codex 교차 리뷰, 모델 라우팅, push 기본값, 400자 HTML 규칙은 일부러 뺐다. Muse 환경에 없거나 대화 방식과 충돌하기 때문이다.
- 페르소나와 말투는 예시다. 받는 사람의 이름, 관계, 말투를 그대로 덮어쓰지 않는다.

## 버전

- 현재 버전은 `VERSION` 파일의 `3.1.23`이다.
- 버전은 베이스 mercedes 버전과 함께 간다.
- 새 팩을 받으면 `CHANGELOG.md`를 먼저 읽고, 기존 파일과 차이를 확인한 뒤 적용한다.
