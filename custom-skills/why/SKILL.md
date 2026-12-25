# 왜 이렇게 됐는지 조사

## 조사하기

- 대상을 파일과 줄, 이름, 설정 키 가운데 하나로 좁힌다. 대화로 정해지지 않으면 한 번만 묻는다.

- 읽기만 한다. 조사하는 동안 파일, 설정, 저장소를 바꾸지 않는다.

- 커밋 이력, 일감과 이슈, 저장소 문서와 결정 기록, 주석과 테스트 순서로 본다. 로컬 저장소는 `muse.exec`로 `git log -L`, `git blame -w -C`, `git log -S`를 돌린다.

- 한 갈래를 읽지 못하면 「조사 실패」와 이유를 적고 다음 갈래로 넘어간다.

## 확신도 붙이기

- 주장마다 문장 앞에 확신도를 붙인다. 말은 직접 확인, 뒷받침됨, 추론, 추측, 모름 다섯 가지만 쓴다. 이 말이 추정 표시를 대신한다.

- 「직접 확인」은 커밋 메시지, 문서, 일감이 이유를 글로 밝혔을 때만 쓴다.

- 「뒷받침됨」은 서로 다른 근거 두 개 이상이 같은 쪽을 가리킬 때 쓴다. 근거가 하나면 「추론」이다.

- 근거 없이 업계 관행으로 짐작하면 「추측」이다. 아무 근거도 없으면 「모름」이라고 쓴다.

## 답하기

- 한 줄 결론과 확신도를 먼저 쓴다.

- 근거마다 커밋 해시, 파일과 줄, 일감 번호를 붙인다.

- 조사했지만 근거가 안 나온 갈래도 적는다.

- 결론이 「모름」이면 누구에게 무엇을 물으면 풀리는지 적는다.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for repository history, files and pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
