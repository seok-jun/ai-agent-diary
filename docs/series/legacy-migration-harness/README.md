---
title: "레거시 이관 하네스 일지"
nav_order: 2.5
has_children: true
has_toc: false
permalink: /series/legacy-migration-harness/
description: "팀이 정한 하네스 안에서 레거시 관리자 화면을 옮기며, 기능 안쪽의 동작까지 찾아 대조한 기록."
---

{%- assign posts = site.pages | where: "parent", page.title | sort: "nav_order" -%}

<div class="series-hero">
  <div class="series-eyebrow"><span>Series · 연재</span><span>총 {{ posts.size }}편</span></div>
  <h1>레거시 이관 하네스 일지</h1>
  <p>회사에서 운영 중인 관리자 화면 14개를 새 시스템으로 옮기는 일을 맡았다. <a href="../agent-sdd/">Agent SDD 개발 일지</a>에는 내 방법론을 기존 사이트에 붙여 본 이야기를 썼다. 이번에는 팀이 정한 하네스 안에서 일했다.</p>
  <p><a href="./001-five-runs-one-screen/">첫 편</a>에서 같은 화면을 다섯 번 채점했다. 두 번째에는 기능이 43개였고 네 번째에는 37개였다. 원본에서 무엇을 옮겨야 하는지 세는 일부터 다시 시작했다.</p>
</div>

<section class="series-group-section">
  <h2>연재 순서</h2>
  <div class="series-index">
    {%- for post in posts %}
    {% include post-row.html post=post number=true %}
    {%- endfor %}
  </div>
</section>

## 자주 나오는 이름

| 이름 | 이 연재에서 가리키는 것 |
| --- | --- |
| 원본 / 새 시스템 | 운영 중인 레거시 관리자 화면 / 그 동작을 옮길 API 서버와 웹 화면 |
| 처음 넘겨받은 코드 | 프로젝트 시작 전에 다른 개발자가 하네스 없이 전 화면을 원본과 1:1로 옮겨 둔 코드 |
| 앞 단계 / 이번 단계 | 범용 이관 스킬로 한 번 옮긴 작업 / 같은 대상을 동작 목록부터 다시 만들어 옮긴 작업 |
| 화면 A~N | 대상 화면 14개에 붙인 이름. 같은 글자가 나오면 같은 화면이다. |
| 팀 하네스 | 팀이 정한 작업 절차와 규칙. 훅은 도구가 명령을 실행하기 전에도 개입할 수 있다. |
| 추출 · 구현 · 검토 · 보충 | 원본 동작을 적고, 옮기고, 대조하고, 남은 차이를 고치는 네 단계 |
| 설계 세션 / 실행 세션 | 절차를 설계하고 진행을 지켜본 세션 / 팀 하네스 안에서 화면별 작업을 돌린 세션 |
| 격리 세션 | 그때 확인할 파일만 읽도록 따로 띄운 에이전트. 원본을 처음 읽을 때는 다른 세션의 검토 결과를 볼 수 없다. |
| DB 대조 | 원본과 새 시스템의 조회문을 같은 개발 DB에서 같은 조건으로 실행해 질문별 기대 결과와 대조하는 일 |
| 1차 통과 / 완전 완료 | 미룸이나 결정 대기만 남아 다음 화면으로 넘어갈 수 있는 상태 / 완료 조건 일곱 개가 모두 충족된 상태 |
