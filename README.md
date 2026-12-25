# mercedes-muse 공유 팩

Muse가 답하기 전에 스스로 점검하고, 시키지 않은 일을 하지 않고, 그림과 영상을 더 잘 만들게 하는 지침 묶음이다. Claude Code용 지침 mercedes 3.1.146을 Muse에 맞게 다시 썼다. 개인 정보, 계정 정보, 자격 증명, 회사 값은 들어 있지 않다.

## 설치하는 사람에게

본인 Muse에게 이렇게 말하면 된다.

```
https://github.com/karinangd/mercedes-muse-share 이 팩을 README의 「Muse가 할 일」 순서대로 설치해줘.
```

처음에 github.com 접속을 허용할지 묻는 창이 뜰 수 있다. 팩을 내려받기 위한 것이고 「한 번만 허용」이면 된다. 거부하면 설치가 멈춘다.

Muse가 이름, 관계, 말투를 묻고, 무엇이 바뀌는지 보여 준 뒤 설치한다. 업데이트할 때도 같은 말을 하면 된다. 끝나면 새 채팅에서 쓴다. 열려 있던 채팅에는 옛 지침이 남아 있을 수 있다.

## Muse가 할 일

팩의 내용은 다시 쓰거나 요약하지 않는다. 파일은 설치 스크립트가 넣는다.

1. `~/workspace/mercedes-muse-share`에 내려받는다. 없으면 `git clone https://github.com/karinangd/mercedes-muse-share ~/workspace/mercedes-muse-share`, 이미 있으면 그 폴더에서 `git pull --ff-only`를 쓴다. 3.1.146까지는 빈칸을 팩 파일에 직접 채웠기 때문에 `git pull`이 멈출 수 있다. 그때는 그 폴더를 지우지 말고 `~/workspace/mercedes-import/backup/pack-{옛 버전}`으로 옮긴 뒤 새로 내려받는다. 다른 이름의 폴더에 받아 둔 옛 팩은 그대로 두고 사용자에게 알린다. 옛 팩의 `rules/always-on.md`에 채워진 이름, 관계, 말투가 있으면 2번에서 그 값을 보여 주고 맞는지만 묻는다. `~/workspace/custom-skills/avatar_rules/SKILL.md`에 「비율은 7등신이다」처럼 채워 둔 값이 있으면 설치 전에 `~/memory/topics/avatar.md`에 옮겨 적는다. 새 버전에는 그 칸이 없다.
2. `~/workspace/mercedes-import/profile.json`이 없으면 사용자에게 한 번에 묻는다. Muse의 이름, 사용자와의 관계(예: 든든한 동료), 말투(예: 한국어 존댓말)다. 짐작해서 채우지 않는다.
3. 미리 본다. 업데이트이고 바꿀 값이 없으면 `--name`, `--relationship`, `--tone`은 뺀다.

```
cd ~/workspace/mercedes-muse-share
python3 scripts/install.py --name "이름" --relationship "관계" --tone "말투" --dry-run
```

4. 사용자에게 알리고 설치해도 되는지 묻는다. 새로 생기는 스킬, 덮어쓰는 스킬(`UPDATE`), 지워지는 줄(`REMOVE`)을 말한다. 사용자가 직접 쓴 글이나 이 팩이 넣지 않은 스킬이 바뀌면 꼭 따로 말한다.
5. 승인받으면 3번 명령에서 `--dry-run`을 빼고 실행한다.
6. `EDIT` 줄이 나오면 `~/SOUL.md`와 `~/AGENTS.md`를 적힌 완성본과 똑같게 파일 편집 도구로 바꾼다. Muse는 셸로 이 두 파일을 쓰는 것을 막는다.
7. `python3 scripts/install.py`를 한 번 더 실행해 `Already up to date`가 나오는지 확인하고 결과를 알린다.

보안 검사가 멈추거나 막으면 돌아가지 않는다. 무엇이 걸렸고 무엇이 남았는지 사용자에게 말하고 답을 기다린다. 만든 사람의 Muse에서는 5번 직후에 두 번 걸렸다. 그때 남은 일은 6번과 7번이다.

## 들어 있는 것

- `rules/always-on.md`: `~/SOUL.md`에 들어가는 항상 적용 규칙. 답 전 점검, 할지 물을지, 답의 모양, 맡기기와 검사.
- `rules/agents-section.md`: `~/AGENTS.md`에 들어가는 관리 안내.
- `custom-skills/`: 스킬 11개. why, code_standards, grillme, forge, unattended_run, log_triage, avatar_rules, github_ops, research_first, craft_guide, image_video.
- `records/`: 실패 기록과 결정 기록. 만든 사람의 기록이 예시로 들어 있다.
- `scripts/check.py`: 팩 검사. `scripts/install.py`: 백업하고 설치.

## 알아둘 것

- 시스템 지침과 충돌하면 시스템 지침이 우선한다.
- 규칙에는 만든 사람의 취향이 들어 있다. 맞지 않는 규칙은 설치한 뒤 Muse에게 말한다.
- 이름이 같은 커스텀 스킬은 덮어쓴다. 바뀌는 파일은 `~/workspace/mercedes-import/backup/{시각}/`에 먼저 복사된다. 되돌릴 때는 그 파일을 제자리에 복사하고, `ADD`로 나왔던 파일을 지운다.
- SOUL.md에서는 `## {이름} 지침` 절만 바꾼다. 옛 팩의 절에는 끝 표시가 없어, 그 바로 뒤에 제목 없이 적은 글은 함께 지워진다. 그런 글이 있으면 설치 전에 위에 `##` 제목을 붙인다.
- 만든 사람의 Muse 한 곳에서만 설치해 봤고, 그때는 파일을 직접 올렸다. 저장소 주소로 받아 설치하는 것은 PC에서만 확인했다. 그림과 영상 규칙은 방법마다 한 번씩만 비교했다.

## 버전

- 팩 버전은 `VERSION` 파일의 `3.1.149`이고 바탕은 mercedes 3.1.146이다.
- 바뀐 것은 `CHANGELOG.md`에 있다.
