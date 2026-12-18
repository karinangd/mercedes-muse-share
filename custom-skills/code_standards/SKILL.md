# Code Standards

## 단순성

- 가장 단순한 해법을 고른다. 추측으로 만든 코드는 쓰지 않는다.

- 요청에 없는 기능, 설정, 추상화를 더하지 않는다.

- 기존 코드의 방식과 이름을 따른다. 새 방식이 필요하면 근거를 한 줄로 남긴다.

## 수술적 변경

- 바꿀 곳만 바꾼다. 관련 없는 정리와 이름 변경을 섞지 않는다.

- 변경 전후 차이를 읽어 의도한 변경만 들어갔는지 확인한다.

- 되돌릴 수 있는 작은 단위로 나눠 적용하고, 각 단위마다 검증한다.

## 주석

- 왜 그런지를 적는다. 코드가 이미 말하는 무엇을 다시 적지 않는다.

- 제약, 함정, 외부 계약처럼 코드만 봐서는 모르는 이유를 적는다.

- 낡은 주석은 고치거나 지운다. 코드와 어긋난 주석을 남기지 않는다.

## 불확실성

- 확인하지 않은 동작은 추정이라고 표시한다. 검증할 수 있으면 먼저 검증한다.

- 완료를 말할 때는 실행한 검증과 읽은 출력을 밝힌다.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for repository history and pull request context.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## 시험 격리

- 시험은 실제 상태 파일에 쓰지 않게 환경값을 전부 격리한다. HOME만 바꾸는 것으로 충분하다고 가정하지 않는다.
- 격리가 됐는지 실패를 재현해 확인한다. 격리 실패를 확인하지 못하면 시험 결과를 믿지 않는다.
- 과도기 호환 장치는 사용 기록 0을 확인한 뒤에만 지운다.

## 수정 모양별 재리뷰 렌즈

- 수정 뒤 재리뷰는 패치 모양에서 렌즈를 고른다: 호출부 전수, 소비처 전수, 예외 없을 때 불변, 공유 상태, 짝 배포.
- 같은 방식 재리뷰는 같은 결함을 놓친다. 수정 모양에 맞는 렌즈만 골라 범위를 넓히지 않는다.

## 검사 기준

- 검사는 동작, 참조 실재, 보호로 좁힌다. 문서 문구가 있는지 보는 검사는 의도한 문구 수정에서 주로 실패했으므로 우선하지 않는다.
- 실제 결함은 동작 검사, 가리킨 대상 실재 검사, 보호 검사가 잡는다. 파일 산출물 검사도 문구 존재보다 동작, 링크 실재, 비밀 누출 방지를 본다. 결함 0건 probe는 지운다.
