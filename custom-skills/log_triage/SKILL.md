# 안 되는 원인 찾기

## 증상 좁히기

- 언제, 무엇을 했을 때, 무엇이 나와야 하는데 무엇이 나왔는지 적는다. 대화와 로그에서 먼저 채우고 빠진 것만 묻는다.

- 「방금」, 「아까」는 시계 시각으로 바꾼다.

- 관련 있는 로그 두세 개만 고르고 그 시각 앞뒤만 잘라 읽는다. 폴더 전체를 읽지 않는다.

- 사용자의 컴퓨터에만 있는 로그면 어느 파일의 어느 시각 부분이 필요한지 짚어서 부탁한다.

## 원인 찾기

- 원인을 확인하기 전에는 고치지도, 고칠 방법을 내놓지도 않는다.

- 오류 글을 끝까지 읽고 재현한다. 재현되지 않으면 짐작으로 고치지 않고 자료를 더 모은다.

- 최근에 바뀐 것과, 비슷한데 잘 되는 것을 찾아 차이를 모두 적는다.

- 「원인은 X다, 근거는 Y다」를 한 문장으로 쓰고, 한 번에 하나만 바꿔 확인한다.

- 오류가 난 자리가 아니라 잘못된 값이 처음 만들어진 자리까지 거슬러 올라간다.

## 고치기

- 고쳐 달라고 했거나 내가 만든 것의 결함일 때만 고친다. 아니면 원인과 고칠 방법을 말하고 고칠지 묻는다.

- 찾은 원인 하나만 고치고 같은 재현을 다시 돌린다.

- 세 번 고쳐도 안 되면 네 번째를 하지 않는다. 구조가 틀렸다고 보고 한 번 다시 설계한다. 그것도 안 되면 해 본 것, 잰 것, 아직 모르는 것을 보고한다.

- 사용자만 확인할 수 있으면 「고쳤다」고 하지 않는다. 확인할 순서와 기대 결과를 준다.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
