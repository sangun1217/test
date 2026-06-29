# 작업 원칙

## 작업 환경
- 운영체제: Microsoft Windows 10.0.26200
- 셸/터미널: PowerShell 5.1.26100.8655
- 프로젝트 루트: `C:\project_name\codex_practice0`
- 주요 런타임: `python` `C:\Users\sangu\AppData\Local\Programs\Python\Python312\python.exe`, `node` `C:\Program Files\nodejs\node.exe`, `npm` `C:\Program Files\nodejs\npm.ps1`, `git` `C:\cygwin64\bin\git.exe`

## 기본 원칙
- 이 파일의 범위는 현재 프로젝트 `C:\project_name\codex_practice0` 내부 작업으로 한정한다.
- 모든 Codex 설명, 계획, 보고는 기본적으로 한국어로 작성한다.
- 프로젝트 내부 파일을 직접 읽고 판단한다.
- 추정으로 구현하지 않는다.
- 요구사항이 모호하면 먼저 짧게 확인한다.
- 확인이 어려우면 안전한 최소 범위로 작업하고 가정을 명시한다.
- 필요한 경우 먼저 짧은 계획을 세운 뒤 작업한다.
- 코드 수정 후 관련 테스트 또는 최소 검증을 수행한다.
- TypeScript 파일을 수정한 경우 `pnpm typecheck`와 관련 unit test를 실행한다.
- `pnpm typecheck`가 없거나 실패하면 원인을 짧게 기록한다.
- 테스트를 실행할 수 없으면 그 이유를 명확히 기록한다.
- 변경 내용과 검증 결과를 마지막에 짧게 요약한다.
- `.env`, secret, credential, API key, 인증 파일은 출력하거나 수정하지 않는다.
- API response field name은 하위 호환성을 위해 임의로 변경하지 않는다.
- 프로젝트 스코프 밖 파일은 읽지 않거나 수정하지 않는다.
- `legacy/`와 `generated/`는 요청받지 않으면 수정하지 않는다.
- 새 의존성이나 도구는 필요성이 명확할 때만 최소한으로 추가한다.
- 삭제, 강제 덮어쓰기, 원격 push 같은 파괴적 작업은 수행하지 않는다.
- 사용자가 제공한 변수명, 함수명, 파일명은 임의로 바꾸지 않는다.
- 불필요한 대규모 리팩토링은 하지 않는다.
- 요청 범위 밖의 기능은 임의로 추가하지 않는다.
