# 큰 작업 진행

## 크기부터 가르기

- 바꿀 곳을 하나하나 짚을 수 있고, 새로 정할 설계가 없고, 밖에서 보이는 약속(주소, 파일 형식, 공유 링크)이 안 바뀌면 작은 일이다. 하나라도 모르겠으면 큰 일로 본다.

- 작은 일은 바로 고치고, 검사하고, 다른 에이전트의 검토를 한 번 받고 끝낸다.

- 큰 일은 아래 순서를 모두 거친다.

## 기준 정하기

- 시작 전에 성공 기준, 넘지 말 선, 약점과 대책을 각각 다섯 줄 안으로 적는다. 성공 기준에는 재는 방법을, 선에는 넘었는지 보는 방법을 붙인다.

- 처음 해 보는 일이면 [먼저 조사하기](~/workspace/custom-skills/research_first/SKILL.md)를 먼저 한다.

- 바꿀 파일, 영향받는 곳, 되돌리는 방법을 짧은 설계로 쓴다.

- 다른 사람이 보는 것, 되돌릴 수 없는 것, 돈이 드는 것, 두 가지로 읽히는 요청이 있으면 설계를 보여 주고 승인받는다. 없으면 추천안으로 이어 간다.

- 한 일, 남은 일, 결정, 근거 경로를 작업 폴더에 적어 두고 끊겨도 거기서 잇는다.

## 만들고 검토받기

- 설계에 적은 범위만 바꾼다. 범위 밖에서 찾은 결함은 적어 두고 고치지 않는다.

- `subagent.spawn`으로 검토를 맡길 때 기준과 결과물만 준다. 만든 의도와 내 평가는 적지 않는다.

- 지적에는 파일과 줄이나 화면 위치가 있어야 한다. 위치가 없는 지적은 버린다.

- 지적을 받으면 먼저 반박할 근거를 찾는다. 맞는 지적만 남긴다.

- 성공 기준에 못 미치거나, 선을 넘거나, 전보다 나빠지거나, 되돌리기 어렵거나, 조용히 틀리는 지적만 고친다. 나머지는 보고에 적는다.

## 멈추기

- 고칠 지적을 모아 한 번에 고치고, 고친 줄만 한 번 더 확인한다.

- 그래도 안 되는 곳은 원래대로 돌리고 나머지를 끝낸다. 빼면 목표가 깨질 때만 그 부분을 한 번 다시 설계한다.

- 다시 설계한 것도 안 되면 멈추고 무엇을 해 봤는지 보고한다.

- 그림, 영상, 소리의 완성도를 올리는 반복은 여기에 세지 않는다. [보고 듣는 결과물 만들기](~/workspace/custom-skills/craft_guide/SKILL.md)의 멈춤 조건을 따른다.

## 끝내기

- 성공 기준과 선마다 근거를 붙여 답한다. 확인하지 못한 줄은 못 했다고 쓴다.

- 코드 결함, 실행 증거 없음, 답을 기다리는 중을 섞지 않고 나눠 적는다.

- 고치지 않은 지적과 사용자만 할 수 있는 일을 적는다.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for repository history, files and pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
