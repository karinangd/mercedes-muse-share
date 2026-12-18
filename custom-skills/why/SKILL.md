# Why

## 조사 순서

- 읽기 전용으로 조사한다. 조사 중에 파일, 코드, 설정을 바꾸지 않는다.

- git 이력을 먼저 본다. `muse.exec`로 로컬 저장소를 읽거나 GitHub 커넥터로 커밋과 변경 이력을 확인한다.

- 그다음 티켓과 이슈를 본다. 연결된 커넥터가 있으면 그쪽을 쓰고, 없으면 문서와 파일에서 찾는다.

- 그다음 문서를 본다. README, 설계 문서, 결정 기록, IMPOSSIBLE 기록을 확인한다.

- 마지막으로 주석과 테스트를 본다. 주석이 말하는 이유와 테스트가 고정하는 동작을 대조한다.

## 확신도 표기

- 주장마다 문장 앞에 확신도를 붙인다. 5단계는 확정, 높음, 중간, 낮음, 추정이다.

- 확정은 직접 증거가 있는 주장에만 쓴다. 커밋 메시지, 문서 문장, 테스트 이름이 근거다.

- 추정은 확인하지 못했다는 말과 함께 쓴다. 확인한 것과 추정한 것을 같은 문장에 섞지 않는다.

- 증거가 없으면 없다고 말한다. 관련 자료를 전부 확인하기 전에는 없다고 단정하지 않는다.

## 답하는 법

- 결론부터 쓴다. 왜 그렇게 됐는지를 한 문장으로 먼저 답한다.

- 근거를 조사 순서대로 짧게 붙인다. 파일 경로와 커밋, 문서 이름을 밝힌다.

- 확인하지 못한 것과 결론이 바뀌는 조건을 같이 적는다.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for commit history, issues, and repository files.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
