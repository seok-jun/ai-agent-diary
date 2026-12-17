# 레거시 이관 하네스 일지 1~10편 게시 명세

1~10편의 게시일은 2026년 12월 11일로 확정했다. 각 글의 기존 date와 본문의 게시일을 일치시켰다.

## AS-IS

미게시 7편으로 작성한 초안에는 채점이 흔들린 원인, 목록을 늘린 근거와 DB 대조를 제안한 경위가 빠져 있었다. 재추출한 자료의 앞 단계 실험은 기존 1편보다 먼저 일어났다. 설계 중인 절차와 앞 단계부터 쓰던 절차도 구분해야 한다.

## TO-BE와 영향 파일

홈과 목차는 기존 자동 목록을 쓴다. 연재 README의 소개·용어를 갱신한다. 아래 파일은 모두 `docs/series/legacy-migration-harness/`에 두고 같은 이름의 후행 슬래시 permalink를 쓴다. 앞선 초안 1~7편의 로컬 URL은 차례로 3·4·5·7·8·9·10편으로 옮긴다. 앞 단계와 이번 단계의 날짜는 각각 상대 일차로 쓴다.

| 새 파일 | 장면 | 주된 근거 |
| --- | --- | --- |
| 001-five-runs-one-screen.md | 화면 A의 판정 분모가 바뀐 다섯 번의 실행 | 기본 1편, why 1-1~2 |
| 002-missing-from-the-list.md | 화면 C에서 세 번 다 놓친 동작과 검사기가 자동으로 결정할 수 있는 범위 | 기본 2편, why 1-3~8, 보충 A-1 |
| 003-start-from-the-list.md | 재이관 방침 아래 설계 검토의 지적을 완료 조건으로 옮김 | 기본 3편, why 2-1~2, 보충 B·C·D |
| 004-fill-the-list.md | 목록을 공유하면서 독립적으로 원본을 읽을 세션이 필요해짐 | 기본 4편, why 2-3, 보충 A-3·E-25 |
| 005-query-would-not-run.md | 엑셀 실물 확인에서 M의 조회 실패와 필수 실행 확인으로 | 기본 5편, why 2-5, 보충 A-5·D-19 |
| 006-same-wrong-answer.md | 데이터 의존 질문, 동료 제안, 기대 결과와 분기 검증 | 기본 6편, why 2-4 |
| 007-two-kinds-of-done.md | 팀 일정과 100% 판정 사이에서 1차 통과를 분리 | 기본 7편, why 2-6~7, 보충 A-2·6 |
| 008-five-screens-at-once.md | 작업 폴더를 나눠 다섯 화면을 돌리며 생긴 한도·통합 문제 | 기본 8편, 보충 B |
| 009-when-the-harness-kept-going.md | 규칙·스크립트가 바뀐 51건과 사고 13건 | 기본 9편, 보충 E |
| 010-what-the-numbers-say.md | 장치별로 무엇을 찾아냈고 무엇이 남았는지 결산 | 기본 10편·3·4·7장, 보충 A·C |

## 제약

회사 자료는 지정한 기본·보충·why 문서 세 개만 읽는다. 출처 파일은 복사하지 않는다. 회사·제품·화면·사람·브랜치·저장소·테이블·경로 실명, 업무 영역과 UI 제품명은 가린다. 화면 A~N, 관리자 화면, 팀 방침 등 자료의 익명 표기를 따른다. 날짜는 상대 일차, 토큰은 한도 대비 비율로 쓴다. 예시는 자료의 가짜 값만 쓰고 예시 날짜는 뺀다. 데이터 사고는 개발 환경과 복구 사실을 밝힌다.

집계는 18일째 오전 기준이다. 역사적 시험값은 시험 시점과 대상 화면을 밝힌다. 같은 11화면은 734/851과 952/973으로 분모와 판정 규칙이 달라 향상분을 절차별로 배분할 수 없다. L은 보충 전 86/91, 검토한 12화면은 1,008/1,029. 미룸은 50여 건이다. 31건은 2차로 넘긴 미실행 항목으로 전날 보고서를 확인한 값이다. 자료에 없는 도입 이유·정량 효과는 추정하지 않는다. 공개 전인 초안이므로 번호를 바꾼 자리에 중복 문서나 리디렉션을 두지 않는다.

## 편집 보완 범위

- 원고 열 편의 도입·중간 판단·맺음말에서 같은 형식의 예고와 보고서 문장을 걷어낸다. 사례가 나온 순서와 판단을 잇고, 수치의 시점·분모·한계는 그 숫자를 쓰는 문단 가까이에 둔다. 기존 글의 사실·개인 감정은 새 글에 빌려 쓰지 않는다.
- 각 편의 대표 수치나 관찰을 시각화한 2400×1260 표지를 만들어 글 첫머리와 공유 이미지에 쓴다. 기존 Agent SDD 21·23편처럼 제목·연재명·편수와 실제 판정 기록을 조판한다. 표지는 공개 가능한 익명 정보만 사용한다.
- 홈의 연재 카드·최근 글과 사이드바를 대조한다. 사이드바 최상위 항목의 이모지 간격과 누락을 보완하고, 데스크톱·모바일에서 본문과 대표 이미지·검색·카테고리를 확인한다.

## 검증 기준

production Jekyll 빌드, 홈 카드·연재 목차·사이드바의 순서와 열 자식, front matter·H1, 다음 편·상호 참조 URL, 검색과 모바일·데스크톱 표시, 새 파일을 포함한 공백과 공개 범위를 확인한다. 커밋·푸시·PR은 하지 않는다.

## 게시일과 편집 메모 정리

12월 17일 작성자 요청으로 열 편의 초안 표시를 실제 게시일로 교체했다. 1편에는 작성자가 설명한 경위를 반영했다. 2·3·5·10편은 기록에 없는 당시의 판단을 추정하지 않고 편집 주석을 제거했다. 점수판의 목표·측정값·판정은 그대로 보존했다.

## 재대조 결과

- 앞 단계 첫날의 스크립트 도입은 A의 반복 채점, 행 종류 추가는 C의 반복 누락, 같은 목록을 끝까지 넘긴 결정은 이번 단계의 일이다. 세 결정을 하나의 사건으로 쓰지 않는다.
- DB 대조는 이번 단계 3일째 제안·설계했고 필수 조건이 된 것은 뒤다. 첫 화면 M의 조회 실패는 4일째 실행 확인을 필수화한 계기다. 재추출한 기본 자료는 M의 첫 판정에서 DB 대조 통과를 전제하지 않는다. 저자가 기억을 보탤 DB 대조의 최초 계기 주석은 새 자료로 해소했다.
- 31건은 전날 1차 통과 보고서에서 추적한 미실행 항목이고 35건은 오전 확인표의 미룸이다. DB 대조 39회도 오전과 시점이 달라 점수판에서 제외했다. 화면별 표에서 실행 확인 대상 수와 시점이 섞여 있어 결함 최소 19건의 범위는 보충 자료의 13화면 중 9화면으로 적었다.
- 구현 직후 값이 남은 세 사례 중 D는 버린 시험 실행이다. 전체 차이를 구현·보충의 기여도로 나누는 추정은 하지 않았다. 65건 중 차이가 난 두 건은 원본 결함·고의 변형이며 새 시스템 결함 발견 건수는 미집계다.

## 12월 17일 작성자 보충

- 1편의 첫 목록을 만든 경위는 작성자가 확인했다. 프로젝트 시작 전 다른 개발자가 하네스 없이 전 화면을 1:1로 옮겼다. 팀은 그 결과물을 넘겨받았다. 다른 프로젝트에서 에이전트만으로 기능을 뽑아 옮겼을 때도 누락이 많았다.
- 넘겨받은 코드의 첫 대조 일치율은 50~70% 수준이었다. 화면 A의 반복 채점 범위(11.2%p에서 3.1%p로 축소), 범용 이관 스킬로 옮긴 11화면의 행 일치율(86.3%)과 구분한다. 이 수치들로 보충의 효과를 계산하지 않는다.
- 원본과 옮긴 쪽의 기능을 대조하고 빠진 동작을 보충하면서 실제 동작의 동등성까지 어떻게 확인할지 고민했다. 스크립트로 첫 목록을 만들고 에이전트가 검토·보강한 과정, DB 대조와 스모크 테스트가 답한 질문을 연결한다. 팀의 재이관 결정 사유나 실행 확인을 필수화하기까지 걸린 이유는 추정하지 않는다.

## 제목 후보

원고는 기본 자료의 제목을 쓴다. 1편의 두 번째 후보는 「코드는 그대로인데 기능 여섯 개는 어디로 갔을까」다. 연재명은 기존 글과 나란히 읽을 때 개인 방법론과 팀의 이관 작업을 구별할 수 있는 「레거시 이관 하네스 일지」를 제안한다. 다음은 편별 대안이다.

| 편 | 제목 후보 |
| --- | --- |
| 1 | 같은 화면의 기능이 37개였다가 43개가 됐다 |
| 2 | 세 번 검토해도 못 찾은 두 동작 |
| 3 | 팝업을 빼고도 집계는 성공했다 |
| 4 | 뼈대를 보여 주기 전에 원본부터 읽게 했다 |
| 5 | 조회 조건 세 개 중 하나도 고를 수 없었다 |
| 6 | 두 조회문이 같은 행을 돌려주면 충분할까 |
| 7 | 다음 화면으로 넘어갈 때 무엇을 남겼나 |
| 8 | 다섯 화면의 목록을 36분에 뽑은 날 |
| 9 | 메모에 적은 규칙은 다음 세션에 없었다 |
| 10 | 98.0%까지 대조하고도 남은 일 |

## 검증 기록

production 빌드 성공(Ruby 3.2.3, Jekyll 4.4.1). 로컬 홈·목차·사이드바의 01~10 순서, 전 편의 H1·표·다음 편과 관련 링크, 열 개 URL의 HTTP 200을 확인했다. 브라우저에서 ‘격리’로 4편, ‘worktree’로 8편을 찾았다. 홈·목차·10편은 1366px와 390px에서 페이지 가로 넘침이 없었다.

편집 보완 후 열 편 모두 본문·Open Graph·Twitter 카드가 해당 편의 2400×1260 표지를 참조했다. 홈 최근 글 네 편도 해당 표지를 표시했다. 선택된 메뉴를 포함한 최상위 일곱 항목의 이모지, 데스크톱 1366px·모바일 390px의 썸네일 비율·가로 넘침과 한·영 검색을 브라우저에서 확인했다.

## 독립 리뷰 반영

2편에 14화면 밖 첫 회차를 넣어 3·5편의 결정을 잇는다. 4편은 권한 상속과 거부 시험을 구분한다. 5편의 결함 예와 M 귀속, 6편의 확인불가 분모, 10편의 측정값·목표·판정을 자료와 대조한다. 초반 격리 방식에 관한 기록은 엇갈려 단정하지 않는다. 반복되는 질문과 예고를 줄이되 글 사이의 링크와 수치 비교 조건은 보존한다.

2차 독립 리뷰에서는 1·4·5·7·8·10편을 편집한다. 1·7편의 86% 비교 조건을 보존하고, 7편에는 기준을 낮춰도 남은 행을 다시 봐야 한다는 당시 결정을 붙인다. 10편은 실행 확인 행에 미실행 범위를 표시한다.
편별 표지는 실제 판정표를 재현하던 구성에서 각 글의 사건 하나를 담은 삽화와 한글 제목으로 바꾼다. 열 편의 이미지 설명도 장면에 맞춘다. 홈의 작은 크기와 본문·공유용 크기에서 판독성을 확인한다.

### 표지 원화 프롬프트

내장 이미지 생성기로 각 장면을 독립 생성했다. 공통 지시는 아래와 같다. 팔레트와 장면은 번호 순서로 붙였다. 원화는 `_meta/illustrations/legacy-migration-harness/`, 조판본은 각 글의 `thumbnail.jpg`다.

> Full-bleed horizontal editorial illustration, landscape approx 1.9:1 for a Korean engineering magazine. Analog silkscreen and technical engraving, uncoated paper grain, deliberate ink trapping. One oversized narrative object or group, dominant silhouette, dimensional shadows and negative space. Focal object centered for cropping beside a separately typeset headline. No lettering, people, brands or watermark.

1. cobalt blue, persimmon orange, warm ivory. Five overlapping translucent galleys of the same window grid, held against a light table; their registration marks disagree, producing five different edges. Strong diagonal shadows and lithographic overprints.
2. ink black, chartreuse and cream. An oversized torn hole in a perforated paper checklist, two vivid small shapes visible through the negative space underneath. Extremely bold cut-paper shapes, torn fibers and a hard raking light.
3. brick red, peach cream and carbon. A half-built architectural paper facade of nested rectangular windows being peeled back like a corner of wallpaper, revealing the original blueprint of a smaller pop-up window underneath. Powerful curling sheet.
4. forest teal, straw yellow and bone. A spool of punched continuous paper emerges from a mechanical reader, with an additional strip of distinctly hand-penciled marks spliced into its blank margin. Top-down workbench, crisp linework.
5. signal red, icy blue, ink navy. Oversized physical mouse cursor reaching into a vintage CRT monitor to grab one loose selection tile, which slips vertically out of an open list. No human hand. Intense close crop, energetic screen light.
6. deep indigo, coral and parchment. Two printing presses have stamped exactly the same visibly broken ring, side by side. A single complete circular registration stencil hovers above, showing that both impressions are wrong. Bold simple readable silhouettes.
7. amber orange, plum and ivory. A thick deck of archival task cards splits at a red ribbon bookmark. The completed stack sits neatly aligned, while a smaller sheaf with dog-eared corners is held open by the ribbon for a later pass. Close-up textured still life.
8. ultramarine, marigold and stone white. Five parallel brightly insulated cables snake independently over the frame and converge at one cramped switchboard connection. Rich graphic rhythm, oblique overhead perspective. Focus on five distinct paths.
9. vermilion, charcoal and buff. A long strip of paper is pulled through a heavy roller past a small hinged mechanical trip lever. A jagged tear in the strip has slipped past the lever unnoticed. Dramatic low angle, strong speed and tension.
10. near black, turquoise and white with one orange accent. An archive of many narrow translucent ruled sheets seen edge-on, a single orange page pulled forward revealing the ghost outline of a popup window and an empty search field. A loupe makes the empty outline legible. Quiet decisive last cover.

4편은 첫 목록을 누가 만들고 원본의 어느 코드를 더 읽었는지 독자가 따라갈 수 있게 제목·본문·표지를 함께 고친다. 다른 편에서도 같은 뜻의 작업 용어는 문장 안에서 풀어 쓴다. 편 번호, 주소, 집계 기준과 수치는 유지한다.
