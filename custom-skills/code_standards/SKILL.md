# 코드 기준

## 작게 고치기

- 문제를 푸는 가장 적은 코드를 쓴다. 시키지 않은 기능, 설정, 추상화, 일어날 수 없는 경우의 오류 처리를 넣지 않는다.

- 바뀐 줄마다 요청과 바로 이어져야 한다. 옆 코드의 모양, 이름, 주석을 겸사겸사 고치지 않는다.

- 파일에 이미 있는 방식과 이름을 따른다.

- 내 변경 때문에 안 쓰게 된 것과 거짓이 된 주석은 지운다. 원래 있던 죽은 코드는 알리기만 한다.

## 주석 쓰기

- 코드가 말하지 못하는 것만 적는다. 이유, 제약, 짝이 되는 다른 파일, 외부 도구의 동작이 여기에 든다.

- 이름을 풀어 쓴 주석과 옮겨 온 원본을 알리는 주석은 쓰지 않는다.

- 「측정함」이라고 쓰려면 무엇으로 쟀는지도 쓴다.

## 확인하기

- 버그는 고치기 전에 실패하는 재현을 먼저 만든다. 고친 뒤 같은 재현을 돌린다.

- 바꾼 곳에 닿는 검사만 `muse.exec`로 돌리고 출력을 읽는다. 바뀌지 않은 코드의 통과한 검사를 다시 돌리지 않는다.

- 검사는 동작, 가리킨 대상이 실제로 있는지, 비밀이 새지 않는지를 본다. 문구가 들어 있는지만 보는 검사는 만들지 않는다.

- 시험이 실제 상태 파일을 건드리지 않게 임시 폴더에서 돌린다.

- 고친 뒤에는 그 함수를 부르는 곳과 그 값을 쓰는 곳을 전부 찾아 본다.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for repository history, files and pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
