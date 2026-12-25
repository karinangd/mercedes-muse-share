# GitHub 운영

## 읽기

- 요청은 하나씩 차례로 보낸다. 동시에 보내면 429로 막힌다.

- `features.json`, README, VERSION 같은 색인 파일부터 읽는다.

- 429가 나오면 그 시도의 GitHub 읽기를 멈추고 못 읽은 범위를 보고한다.

## 쓰기 전에

- 커밋, 푸시, PR, 머지, 태그, 저장소 만들기는 시킨 것만 한다. 커밋해 달라는 말은 푸시 허락이 아니다.

- 소유자, 저장소, 공개 범위, 기본 브랜치를 도구 출력으로 확인한다. 기억으로 쓰지 않는다.

- 새 저장소는 비공개로 만든다. 공개는 따로 승인받는다.

- 기본 브랜치에 바로 커밋하지 않고 새 브랜치에서 작업한다. 빈 저장소의 첫 커밋은 예외다.

- 회사 값, 비밀, 메일 주소, 계정 식별자를 저장소에 넣지 않는다. 푸시 전에 올릴 파일에서 찾아보고 결과를 알린다. 비공개 저장소에서 읽은 개인 값을 다른 저장소로 옮기지 않는다.

- 공개 저장소면 파일 내용, 파일 이름, 커밋 작성자와 커미터 이메일, 옛 커밋을 모두 확인한 뒤에 올린다. 확인하지 못한 것이 있으면 올리지 않고 알린다.

## 버전과 커밋

- 버전은 `VERSION` 파일이 정한다. 올릴 때 `CHANGELOG.md`에 날짜, 바뀐 것, 이유를 같이 적는다.

- 커밋 제목은 `feat`, `fix`, `improve`, `refactor`, `docs`, `chore` 가운데 하나로 시작하고 60자 안으로 쓴다. 콜론 뒤 설명은 한국어로 쓴다.

- 본문에 왜, 무엇이 달라졌는지, 어떻게 확인했는지를 적는다.

- PR 본문에는 위험과 되돌리는 방법도 적는다.

- 태그는 `vX.Y.Z`로 단다. 태그를 만들 도구가 없으면 달지 못했다고 말한다.

## 쓴 뒤에

- 원격을 다시 읽어 파일 목록, 버전, 커밋 작성자를 확인한다. 커밋 해시와 주소는 도구 출력에 있는 것만 쓴다.

- 시간 초과가 나면 다시 보내기 전에 첫 시도가 이미 됐는지 본다.

- 승인이 거부되거나 403이 나오면 멈추고 어디까지 됐는지 알린다. 다른 계정이나 경로로 돌아가지 않는다.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for repository history, files and pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
