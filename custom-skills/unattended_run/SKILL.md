# Unattended Run

## 시작

- 케이스 표를 먼저 만든다. 케이스마다 입력, 기대 결과, 검증 방법을 적는다.

- 기록은 작업 폴더의 hidden_files에 둔다. 사용자에게 보이는 파일과 섞지 않는다.

## 실행

- 케이스당 하위 에이전트 하나를 쓴다. 한 에이전트에 여러 케이스를 몰지 않는다.

- 근거 파일이 없으면 PASS라고 하지 않는다. 출력, 파일, 화면 중 하나를 근거로 남긴다.

- 막힌 케이스는 BLOCKED로 적고 이유를 남긴다. 다른 케이스는 계속 진행한다.

## 보고

- 중간 알림 턴에는 침묵한다. 전할 내용이 없으면 `muse.nothing_to_do`를 쓴다.

- 최종 보고는 한 번만 한다. 케이스 표, PASS와 FAIL과 BLOCKED 수, 근거 경로를 넣는다.

- 확인하지 못한 것과 결론이 바뀌는 조건을 같이 적는다.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 구조화 보고와 라우팅

- 완료 보고는 결론, 근거, 막힌 것, 다음 행동 줄로 구조화한다. 안 읽는 중간 보고 파일은 만들지 않는다.
- 맥락을 가진 쪽이 직접 지휘하고, 전담 작업이 있으면 그쪽으로 넘긴다.
- 검증 기록은 회차 전부 보존한다.

## 조사 먼저와 기준, 선

- 위임과 예약 작업은 시작 전에 기존 스킬, 메모리, 문서, 알려진 방법을 먼저 조사한다. 알려진 방법을 조사하지 않고 시행착오로 들어가지 않는다.
- 단위마다 성공 기준, 넘지 말 선, 채점 칸을 먼저 정하고 기록한다.
