# Log Triage

## 전제

- 로그에 닿을 수 있어야 한다. 사용자 PC 장비 로그처럼 닿을 수 없으면, 로그를 어떻게 전달받을지 먼저 정하고 그 전제를 밝힌다.

- 로그 지도부터 만든다. 어떤 로그가 어디에 있고, 어떤 증상을 보여주는지 적는다.

## 증상 창

- 시각, 재현 조건, 기대한 결과, 실제 결과를 먼저 적는다.

- 원인 조사 전에 수정안을 제안하지 않는다. 증상이 확정되기 전에는 고치지 않는다.

## 디버깅 4단계

- 재현한다. 같은 조건에서 같은 증상이 나오는지 확인한다.

- 패턴을 비교한다. 되는 경우와 안 되는 경우의 차이를 찾는다.

- 가설 하나를 세우고 최소 시험으로 확인한다. 한 번에 여러 가설을 바꾸지 않는다.

- 원인을 고치고, 같은 시험으로 다시 확인한다.

## 막힐 때

- 세 번 실패하면 구조를 의심한다. 가정을 목록으로 적고 하나씩 검증한다.

- 확인한 것과 추정한 것을 나눠 적는다. 근거 없는 원인은 추정이라고 표시한다.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
