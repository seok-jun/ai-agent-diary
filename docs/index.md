---
title: "AI Agent Diary"
layout: home
nav_order: 1
permalink: /
last_modified_at: 2026-12-17
search_exclude: true
feature: /standalone/2026-12-17-verifying-the-verifier/
picks:
  - topic: AI 코딩 입문
    question: AI에게 일을 어떻게 맡길까?
    url: /series/agent-sdd/001-ai-task-grading/
    icon: rocket
  - topic: Skill 활용
    question: 반복하는 지시를 줄이려면?
    url: /standalone/2026-07-24-agent-skill-getting-started/
    icon: folder
  - topic: 실험과 검증
    question: AI의 결과를 어디까지 믿을까?
    url: /series/agent-sdd/016-rechecking-the-verdict/
    icon: flask
---

{%- assign posts = site.pages | where_exp: 'p', 'p.date != nil' -%}
{%- assign releases = posts | group_by_exp: 'p', 'p.date | date_to_xmlschema' | sort: 'name' | reverse -%}
{%- assign featured = posts | where: 'url', page.feature | first -%}
{%- assign groups = site.pages | where: 'has_children', true | sort: 'nav_order' -%}
{%- assign sdd = posts | where: 'parent', 'Agent SDD 개발 일지' | sort: 'nav_order' -%}
<div class="diary-content">
  <h1 class="sr-only">AI Agent Diary</h1>
  <article class="spotlight">
    <div>
      <div class="spot-meta">
        <strong><svg width="17" height="19" viewBox="0 0 16 20" fill="currentColor" aria-hidden="true"><path d="M2 3a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16l-6-4-6 4z"/></svg>추천 글</strong>
        <time datetime="{{ featured.date | date_to_xmlschema }}">{{ featured.date | date: "%Y.%m.%d" }}</time>
      </div>
      <h2>{{ featured.title | escape }}</h2>
      <p>일치율 98.3%인 화면에서 조회가 안 됐다.<br>버그를 고치자 이번엔 점수가 더 떨어졌다.</p>
      <a href="{{ featured.url | relative_url }}" aria-label="{{ featured.title | escape }} 읽기">글 읽기 <svg aria-hidden="true"><use href="#diary-arrow"/></svg></a>
    </div>
    <img src="{{ '/assets/images/home/debugging.webp' | relative_url }}" alt="" width="1128" height="752" fetchpriority="high">
  </article>
  <section class="diary-picks" aria-labelledby="start">
    <h2 id="start"><svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true" fill="#fc652b"><path d="M12 0h4l-.3 9 6.2-6.5 3.3 3.1-6.8 6.2L28 11.5v4.7l-9.6-.5 6.6 6.5-3.1 3-6.2-6.6.3 9.4h-4.5l.6-9.4-6.5 6.6-3.1-3.1L9 15.8l-9 .3v-4.5l9 .5-6.4-6.4 3.1-3.1L12 9z"/></svg>처음 오셨다면</h2>
    <div class="paths">
      {% for pick in page.picks %}
      {% assign entry = posts | where: 'url', pick.url | first %}
      <a class="path path-{{ pick.icon }}" href="{{ entry.url | relative_url }}" title="{{ entry.title | escape }}">
        <span class="path-art" aria-hidden="true"></span>
        <span><small>{{ pick.topic }}</small><strong>{{ pick.question }}</strong></span>
        <svg aria-hidden="true"><use href="#diary-arrow"/></svg>
      </a>
      {% endfor %}
    </div>
  </section>
  <div class="diary-columns">
    <section id="articles" aria-labelledby="archive-title">
      <div class="archive-heading">
        <h2 id="archive-title">전체 글 <span aria-live="polite">{{ posts.size }}</span></h2>
        <select aria-label="글 정렬" hidden><option value="new">최신순</option><option value="old">오래된순</option></select>
      </div>
      <div class="filters" role="group" aria-label="글 분류" hidden>
        <button aria-pressed="true" data-group="">전체</button>
        {% for group in groups %}
        <button aria-pressed="false" data-group="{{ group.title }}">{{ group.title | replace: 'Agent SDD 개발 일지', 'Agent SDD' | replace: '레거시 이관 하네스 일지', '레거시 이관' | replace: 'AI에게 물어본 인간의 미래', 'AI와 인간' }}</button>
        {% endfor %}
      </div>
      <div class="entries">
        {% for release in releases %}
        {% assign batches = release.items | group_by: 'parent' %}
        {% for batch in batches %}
        {% assign ordered = batch.items | sort: 'nav_order' %}
        {% unless batch.name == '단독 글' %}{% assign ordered = ordered | reverse %}{% endunless %}
        {% for post in ordered %}
        <div data-parent="{{ post.parent }}">
          <span class="entry-kind">{{ post.parent }}{% unless post.parent == '단독 글' %} · {% if post.nav_order == 0 %}프롤로그{% else %}{{ post.nav_order }}편{% endif %}{% endunless %}</span>
          {% include post-row.html post=post %}
        </div>
        {% endfor %}
        {% endfor %}
        {% endfor %}
      </div>
      <button id="show-more" hidden>글 더 보기 <span aria-hidden="true">↓</span></button>
    </section>
    <aside id="series" aria-label="시리즈와 글쓴이">
      <h2>시리즈</h2>
      {% for group in groups %}
      {% unless group.title == '단독 글' %}
      {% assign count = posts | where: 'parent', group.title | size %}
      <div class="collection">
        <a href="{{ group.url | relative_url }}">{{ group.title }} <small>{{ count }}편</small></a>
        {% if group.title == 'Agent SDD 개발 일지' %}
        {% assign starts = '기초|문서와 Skill|방법론과 재검증' | split: '|' %}
        {% for name in starts %}
        {% assign offset = forloop.index0 | times: 4 %}
        {% assign end = offset | plus: 4 %}
        {% if forloop.last %}{% assign end = sdd.size %}{% endif %}
        <a class="chapter" href="{{ sdd[offset].url | relative_url }}">{{ offset | plus: 1 }}~{{ end }}편 · {{ name }}</a>
        {% endfor %}
        {% endif %}
      </div>
      {% endunless %}
      {% endfor %}
      <a class="bio" href="{{ '/about/' | relative_url }}"><strong>seok jun <svg aria-hidden="true"><use href="#diary-arrow"/></svg></strong>13년차 풀스택 개발자. 회사 일과 개인 프로젝트에 AI 에이전트를 쓰면서 겪은 시행착오를 기록합니다.</a>
      <a class="standalone" href="{{ '/standalone/' | relative_url }}">단독 글 목차 →</a>
    </aside>
  </div>
</div>
