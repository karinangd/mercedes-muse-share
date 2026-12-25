# 자리 비운 동안 끝내기

## 시작하기

- 떠나기 전에 답이 필요한 것이 보이면 한 번에 모아 묻는다. 이미 떠났으면 묻지 않고 시작한다.

- 할 일을 케이스로 나누고 작업 폴더에 표를 만든다. 케이스마다 기대 결과, 확인 방법, 결과, 근거 파일을 둔다.

- 끊겨도 이 표만 보고 이어 갈 수 있게 케이스가 끝날 때마다 고친다.

## 진행하기

- 케이스 하나에 하위 에이전트 하나를 쓴다. 결과는 케이스, 결과, 근거 파일 한 줄로 받는다.

- 결과는 PASS, FAIL, BLOCKED로만 적는다. 근거 파일이 없거나 열리지 않으면 PASS라고 하지 않는다.

- 사용자가 정해야 하는 점을 만나면 짐작하지 않는다. 그 케이스를 BLOCKED로 적고 질문을 남긴 뒤 다음 케이스로 간다.

- 메시지 전송, 구매, 게시, 삭제처럼 승인이 필요한 일은 떠나기 전에 허락받은 것만 한다.

- 막힌 방법을 다른 방법으로 바꾸면 무엇이 막혔고 무엇으로 바꿨는지 표에 적는다.

- 중간 진행은 알리지 않는다. 전할 것이 없는 차례에는 `muse.nothing_to_do`를 쓴다.

## 보고하기

- 모두 끝나면 한 번만 보고한다.

- 케이스별 결과와 근거 위치, FAIL과 BLOCKED의 이유, 바꾼 방법, 사용자가 답할 질문을 넣는다.

- 확인하지 못한 것과 결론이 바뀌는 조건을 적는다.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
