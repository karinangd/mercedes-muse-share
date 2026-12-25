# mercedes-muse 공유 팩

mercedes 3.1.146의 지침을 Muse에 맞게 다시 쓴 공유 팩이다. 개인 정보, 계정 정보, 자격 증명, 회사 값은 들어 있지 않다.

## 들어 있는 것

- `rules/always-on.md`: `~/SOUL.md`에 들어가는 항상 적용 규칙. 답 전 점검, 할지 물을지, 답의 모양, 맡기기와 검사.
- `rules/agents-section.md`: `~/AGENTS.md`에 들어가는 관리 안내.
- `custom-skills/`: 스킬 10개. why, code_standards, grillme, forge, unattended_run, log_triage, avatar_rules, github_ops, research_first, craft_guide.
- `records/`: 실패 기록과 결정 기록. 만든 사람의 기록이 예시로 들어 있다.
- `scripts/check.py`: 팩 검사. `scripts/install.py`: 백업하고 설치.

## 설치

이 저장소 주소를 본인 Muse에게 주고 아래 순서대로 해 달라고 하면 된다.

1. 팩의 최신 버전을 `~/workspace/` 아래에 내려받는다.
2. 빈칸을 본인 것으로 바꾼다. `rules/` 두 파일의 `{assistant_name}`(Muse 이름), `{relationship}`(관계, 예: 든든한 동료), `{tone}`(말투, 예: 한국어 존댓말)과 `custom-skills/avatar_rules/SKILL.md`의 `{character_proportion}`(예: 7등신)이다. 빈칸이 남아 있으면 설치가 멈춘다.
3. `python3 scripts/install.py --dry-run`으로 바뀔 파일과 지워질 줄을 본다.
4. `python3 scripts/install.py`로 설치한다.
5. `EDIT` 줄이 나오면 적힌 완성본과 똑같게 파일 편집 도구로 바꾼다. Muse는 셸로 SOUL.md와 AGENTS.md를 쓰는 것을 막는다.
6. 한 번 더 실행해 `Already up to date`가 나오면 끝이다. 새 사이드 채팅에서 확인한다.

## 주의

- 시스템 지침과 충돌하면 시스템 지침이 우선한다.
- 이름이 같은 커스텀 스킬은 덮어쓴다. 바뀌는 파일은 `~/workspace/mercedes-import/backup/{시각}/`에 먼저 복사된다.
- SOUL.md에서는 `## {이름} 지침` 절만 바꾼다. 3.1.23 팩을 다른 이름으로 붙였다면 옛 절이 남으니 직접 지운다. 같은 이름이어도 옛 절에는 끝 표시가 없어, 그 바로 뒤에 제목 없이 적은 글은 함께 지워진다. 그런 글이 있으면 설치 전에 위에 `##` 제목을 붙인다.
- 규칙에는 만든 사람의 취향이 들어 있다. 맞지 않는 줄은 설치 전에 지운다.
- 만든 사람의 Muse 한 곳에서만 설치해 봤다.

## 버전

- 현재 버전은 `VERSION` 파일의 `3.1.146`이다. 바탕이 된 mercedes 버전을 따른다.
- 새 팩을 받으면 `CHANGELOG.md`를 먼저 읽는다.
