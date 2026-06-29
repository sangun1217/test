# `index.html` 전용 Stop hook

## 목적
- Codex 작업 종료 시 `index.html`이 수정된 경우에만 자동 커밋한다.
- `index.html` 변경이 없으면 아무 것도 커밋하지 않는다.
- 다른 파일은 자동 커밋 대상에 포함하지 않는다.

## 파일 구조
- `.codex/rules/default.rules`
- `.codex/hooks.json`
- `tools/hooks/auto_commit_index_html.py`
- `.codex/logs/auto_commit_index_html.log`

## Rules 역할
- Windows: `py tools/hooks/auto_commit_index_html.py`만 sandbox 밖 실행 allow
- macOS/Linux: `python3 tools/hooks/auto_commit_index_html.py`만 sandbox 밖 실행 allow
- `git commit`, `git add .`, `git add -A`, `py` 단독 실행은 자동 allow하지 않는다.

## Stop hook 역할
- Codex `Stop` 이벤트에 OS별 wrapper 명령을 등록한다.
- Windows command: `py tools/hooks/auto_commit_index_html.py`
- macOS/Linux command: `python3 tools/hooks/auto_commit_index_html.py`

## Wrapper 동작
1. `git rev-parse --show-toplevel`로 repo root를 찾는다.
2. `.codex/logs/auto_commit_index_html.log`를 append 모드로 준비한다.
3. 실행 시각, repo root, Python executable, OS 정보를 로그에 기록한다.
4. Python 실행 가능 여부, Git 실행 가능 여부, Git repo 여부, `index.html` 존재 여부, `git user.name`, `git user.email`, `.git/index.lock` 존재 여부를 확인한다.
5. `git status --porcelain -- index.html`로 `index.html` 변경 여부만 확인한다.
6. 변경이 없으면 `NO_INDEX_HTML_CHANGE`를 기록하고 종료한다.
7. 변경이 있으면 `INDEX_HTML_CHANGED`를 기록하고 `git add -- index.html`만 실행한다.
8. `pre-commit`이 설치되어 있으면 `sys.executable -m pre_commit run --files index.html`을 실행한다.
9. `pre-commit`이 없으면 `PRE_COMMIT_NOT_INSTALLED_SKIP`를 기록하고 계속 진행한다.
10. `pre-commit` 실패 시 commit하지 않고 종료한다.
11. `pre-commit` 이후 다시 `git add -- index.html`만 실행한다.
12. staged 변경이 없으면 `NO_STAGED_INDEX_HTML_CHANGE`를 기록하고 종료한다.
13. staged 변경이 `index.html`만 있는지 확인한다.
14. staged 변경이 있으면 `git commit -m "auto: update index.html"`을 실행한다.
15. 성공 시 `COMMIT_SUCCESS`와 commit hash를 기록한다.

## 로그 위치
- `.codex/logs/auto_commit_index_html.log`

## Trust 필요 여부
- 실제 Stop hook 실행을 위해 사용자가 `/hooks`를 적용해야 할 수 있다.
- rules 기반 sandbox 밖 실행을 위해 사용자가 rules trust를 승인해야 할 수 있다.

## 테스트 방법
- `index.html`만 수정한 뒤 Stop hook이 `auto: update index.html` 커밋을 생성하는지 확인한다.
- `index.html` 외 파일만 수정한 뒤에는 커밋이 생성되지 않는지 확인한다.
- `pre-commit`이 없는 환경에서 `PRE_COMMIT_NOT_INSTALLED_SKIP` 로그가 남는지 확인한다.
