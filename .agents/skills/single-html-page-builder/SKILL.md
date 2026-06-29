---
name: single-html-page-builder
description: Build or update a single-file HTML page in index.html using the html-builder agent, then run a lightweight review workflow for a single-file HTML page.
---

# single-html-page-builder

이 skill은 사용자의 자연어 요청을 받아 현재 저장소의 `index.html` 하나만 생성하거나 수정하는 재사용 workflow다.
실제 HTML 작업은 확인된 `html_builder` agent에 맡기고, 완료 후 간단한 코드리뷰 검사를 수행한다.
이 skill은 hook을 직접 실행하지 않으며, 턴 종료 후 기존 Stop hook이 `index.html` 변경을 기준으로 동작할 수 있음을 안내하는 역할만 한다.

## 목적

- 단일 파일 페이지 작업을 `index.html` 하나로 제한한다.
- HTML, CSS, JavaScript를 모두 같은 파일 안에 유지한다.
- `html_builder` agent를 일관되게 사용한다.
- 구현 후 최소 코드리뷰 검사를 수행한다.
- 기존 Stop hook 자동 커밋 흐름과 충돌하지 않도록 역할을 분리한다.

## 전제 조건

- git root는 현재 저장소여야 한다.
- repo-local agent 파일 `[.codex/agents/html-builder.toml](C:\project_name\codex_practice0\.codex\agents\html-builder.toml)` 이 존재해야 한다.
- agent의 실제 이름은 `html_builder` 여야 한다.
- repo-local hook 파일 `[.codex/hooks.json](C:\project_name\codex_practice0\.codex\hooks.json)` 과 Stop hook 스크립트 `[tools/hooks/auto_commit_index_html.py](C:\project_name\codex_practice0\tools\hooks\auto_commit_index_html.py)` 가 이미 존재할 수 있다.

## Workflow

1. 사용자의 페이지 요구사항을 확인한다.
2. 부족한 정보가 있으면 최대 3개만 질문한다.
3. 답변이 없으면 합리적인 기본값으로 진행하고, 어떤 내용을 추정했는지 마지막에 보고한다.
4. 확인된 agent name `html_builder` 를 사용해 `index.html` 하나만 생성하거나 수정한다.
5. HTML, CSS, JavaScript는 모두 `index.html` 안에 작성한다.
6. React, Vue, npm, 외부 CDN은 사용하지 않는다.
7. semantic HTML과 모바일 반응형 viewport를 적용한다.
8. 구현 후 코드리뷰를 수행한다.

## 실행 규칙

- 작업 대상은 항상 현재 저장소의 `index.html` 하나뿐이다.
- 사용자가 명시적으로 요구하지 않으면 `index.html` 외 파일을 만들거나 수정하지 않는다.
- 별도 CSS 파일, JS 파일, 이미지 파이프라인, 빌드 설정, 프레임워크 구조를 추가하지 않는다.
- 구현은 반드시 브라우저에서 바로 열 수 있는 정적 HTML 형태여야 한다.
- 기존 파일이 있으면 먼저 읽고 필요한 범위만 수정한다.
- 사용자가 답변하지 않아도 멈추지 말고 기본값으로 진행하되, 추정값을 숨기지 않는다.

## Agent 사용 방식

- 사용할 agent source file: `[.codex/agents/html-builder.toml](C:\project_name\codex_practice0\.codex\agents\html-builder.toml)`
- 사용할 실제 agent name: `html_builder`
- 이 skill은 HTML 페이지 구현을 직접 장황하게 재설계하기보다, `html_builder` agent가 `index.html` 단일 파일 제약 안에서 작업하도록 유도한다.

`html_builder` agent에게 전달해야 하는 핵심 제약:

- 현재 프로젝트의 `index.html` 만 작업
- HTML/CSS/JS 모두 한 파일 안에 유지
- 외부 CDN 금지
- React, Vue, npm 금지
- semantic HTML 적용
- 반응형 레이아웃 적용
- 사용자의 주제와 섹션 요구사항 반영

## 질문 규칙

질문은 정말 필요한 경우에만 한다.
최대 3개까지만 묻는다.
질문 예시는 아래 범주 안에서 고른다.

- 전체 분위기: 프리미엄, 대중적 OTT, 매거진형
- Hero 정보 밀도: 간결형, 균형형, 정보형
- 카드 인터랙션 강도: 보수형, 표준형, 적극형

질문 후 답변이 없으면 다음과 같은 기본값으로 진행한다.

- 분위기: 프리미엄 다크 테마
- Hero: 간결형
- 카드 인터랙션: 보수형

## 코드리뷰 체크

구현 후 아래 항목을 반드시 점검한다.

- `<html` 존재
- `<head` 존재
- `<body` 존재
- `<style>` 존재
- viewport meta 존재
- 외부 CDN 또는 외부 script import 없음
- 불필요한 추가 파일 없음
- `index.html` 외 파일 수정 없음

## 코드리뷰 보고 형식

최종 보고에는 최소한 아래를 포함한다.

- 완료한 작업을 쉬운 말로 설명
- 정적 검사 결과
- 미검증 항목
- 미확인 항목

예시 분류:

- 정적 검사 완료: 마크업 존재, viewport 존재, 외부 CDN 없음
- 미검증: 실제 브라우저에서 모바일/태블릿/데스크톱 화면 확인
- 미확인: 사용자가 제공한 참조 이미지와의 시각적 유사도

## Stop hook 연동 규칙

- 이 skill은 hook을 직접 실행하지 않는다.
- 이 skill은 git commit, git push 를 직접 수행하지 않는다.
- 턴 종료 후 기존 Stop hook이 `index.html` 변경 여부를 기준으로 테스트 또는 자동 커밋을 수행할 수 있음을 안내한다.
- hook 동작 여부는 현재 저장소의 기존 설정에 따른다.

## 최종 응답 규칙

최종 응답은 짧고 쉬운 말로 작성한다.
비개발자 사용자를 가정하고 아래 내용을 포함한다.

- 생성 또는 수정한 파일 경로
- 포함한 섹션
- 테스트 결과
- 브라우저 실행 방법
- 답변이 없어서 기본값으로 진행한 경우 그 추정 내용

## 하지 말아야 할 일

- `index.html` 외 파일 수정
- hook 설정 수정
- agent 설정 수정
- git 설정, remote, branch 수정
- git push 실행
- 외부 CDN, npm, React, Vue 도입
