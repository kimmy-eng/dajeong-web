# 다정 화상영어 (다정 원격평생교육원) — 홈페이지

성인 1:1 화상영어 **다정 화상영어**의 정적 웹사이트입니다. (홈페이지 브랜드명은 다정 화상영어, `/study/` 미니노트 안의 브랜드명은 DJ Tutor 미니노트 그대로 유지)
모어톡 홈페이지(`moretalk-web`)와 같은 디자인 토큰·구성으로 만들었고, **성인 과정과 성인 교재만** 다룹니다.

- 대표 도메인: `https://www.dj-tutor.co.kr` (2026-12-20 개통) — `dj-tutor.co.kr` 는 `www` 로 308 연결됩니다. `<link rel="canonical">`·`og:url` 도 `www` 주소입니다.
- **기존 큐샵 사이트(`dajeongedu.kr`)·도메인은 건드리지 않습니다.**

## 구조

| 경로 | 내용 |
|------|------|
| `/` (`index.html`) | 다정 화상영어 홈페이지 (빌드 결과물, 커밋 포함) |
| `/study/` (`study/index.html`) | **DJ Tutor 미니노트** — 매일 아침 갱신되는 주제 7개(성인용 필터 적용)를 실시간으로 읽는 학습 페이지 (빌드 결과물) |
| `/privacy/` (`privacy/index.html`) | 개인정보처리방침 (빌드 결과물) |
| `/terms/` (`terms/index.html`) | 이용약관 — 4주 횟수제·변경·보강 규정 포함 (빌드 결과물) |
| `/assets/textbooks/*.webp` | 교재·스토리북·코믹북 표지·첫 단원 맛보기 이미지 |
| `/assets/brand/*` | 다정 화상영어 홈페이지 로고(`dajeong-logo-horizontal.*`)와 DJ Tutor 미니노트 로고(`djtutor-logo-horizontal.*`)·낙관 엠블럼·파비콘·애플터치 아이콘 |

### 소스 (`src/`)

| 파일 | 역할 |
|------|------|
| `src/index.template.html` | 본문 템플릿 (placeholder 포함) |
| `src/study.template.html` | DJ Tutor 미니노트(`/study/`) 템플릿 — 홈·듣고 따라하기·5분 테스트·완료 화면 |
| `src/styles.css` | `moretalk-web` 과 공유하는 디자인 토큰·컴포넌트 스타일 |
| `src/styles-overrides.css` | 큰 글씨(본문 17px 이상)·다정 화상영어 워드마크 등 추가 스타일 |
| `src/sprite.svg` | 아이콘 SVG 스프라이트 |
| `src/privacy.template.html` | 개인정보처리방침 템플릿 → `privacy/index.html` |
| `src/terms.template.html` | 이용약관 템플릿 → `terms/index.html` |
| `src/config.json` | 상담 링크·전화·이메일·학습 도우미 URL 등 한 곳에서 바꾸는 값 |

### 브랜드 로고 자산 (`assets/brand/`)

**1번 로고**(전통 낙관 '다정') — 흰 배경 원본 `downloads/djtutor-logo-option1.png` 에서 투명 배경으로 만들었습니다. (원본 자산 재생성: `work/brand/make_assets.py`)

| 파일 | 크기 | 용도 |
|------|------|------|
| `dajeong-logo-horizontal.png` / `.webp` | 710×200, 투명 | **홈페이지** 헤더 `.brand-logo` · 푸터 흰 알약 `.footer-logo` — 낙관 '다정' + `다정 화상영어` + `다정 원격평생교육원` (스크립트: `work/brand/make_dajeong_logo.py`) |
| `djtutor-logo-horizontal.png` / `.webp` | 639×200, 투명 | **`/study/` DJ Tutor 미니노트** 헤더·푸터 |
| `djtutor-seal.png` / `.webp` | 512×512, 투명 | 낙관 정사각 엠블럼(테두리 프레임 포함) |
| `favicon-32.png` · `favicon.png`(48) · `favicon-64.png` · `favicon.ico` | 32/48/64 | 파비콘 — 낙관 안쪽 채움 사각형만 잘라 작은 크기에서도 '다정'이 또렷 |
| `apple-touch-icon.png` | 180×180 | iOS 홈 화면 아이콘 — 흰 배경 + 여백 |
| `downloads/djtutor-seal-profile.png` | 1024×1024 | 카카오톡 채널·인스타 프로필용 — 흰 배경 가운데 낙관(원형 크롭 안전) |

### 문구·연락처 바꾸기

1. 상담 카카오 채널·전화·미니노트 주소: `src/config.json` 수정
2. 빌드:

```bash
python3 scripts/build.py
```

`index.html`, `study/index.html`, `privacy/index.html`, `terms/index.html` 이 다시 만들어집니다. (외부 라이브러리 없음, 런타임 빌드 불필요)

### 법적 고지 페이지

- `https://www.dj-tutor.co.kr/privacy/`(개인정보처리방침)와 `/terms/`(이용약관)는 기존 `dajeongedu.kr/GDx55` 문안을 바탕으로 사업자 정보·4주 횟수제 규정(주 1회 1회 · 주 2회 2회 · 주 3회 3회 · 주 5회 4회, 1시간 전 사전 연락, 공휴일 횟수 유지, 2주 이상 연락 시 날짜 연기)에 맞춰 정리했습니다. 문안을 고칠 때는 `src/privacy.template.html` · `src/terms.template.html` 을 수정한 뒤 빌드합니다.
- 메인 페이지와 `/study/` 푸터에 `개인정보처리방침 · 이용약관` 링크가 있습니다.

### 교재 라인업과 단계별 첫 유닛 미리보기 (`src/index.template.html`)

- `#curriculum` 안의 교재 소개(`#books`)는 **라인업만 간결하게** 보여 줍니다(`.bl-lineup` — 생활영어, 비즈니스, 어학시험, 스토리북, 코믹북 5종 칩).
- `더 보기` 버튼(`#textbookMoreBtn`)을 누르면 `#textbookPreview` 가 열리며, **하나의 통합 탭**(`전체 / 스토리북 / 코믹북 / 생활·비즈니스·시험`)과 **하나의 카드 그리드**(`#textbookGrid`, 실제 이미지가 있는 교재 22종 — 스토리북 7 + 코믹북 7 + 목적별 8, 스토리북·코믹북은 레벨마다 대표 1권)로 첫 유닛을 보여 줍니다. 카드를 누르면 `#tbModal` 로 크게 봅니다.

### 교재 미리보기 데이터 (`src/index.template.html`)

- `LEVEL_BOOKS` 상수표 한 곳에서 스토리북·코믹북을 관리합니다. 화면에는 **Level 1 ~ Level 7** 만 보여 주고 내부 단계 숫자·타사 교재명은 쓰지 않습니다. 표의 모든 책(2027-01-02 기준 스토리북 79권·코믹북 28권)은 데이터로 그대로 남고, 맛보기 그리드에는 레벨마다 `pick: true` 표시가 있는 대표 1권만 `lvReadyItems()` 가 골라 붙입니다(pick 표시가 없으면 그 레벨의 첫 책). 대표: 스토리북 `story-lv1-goldilocks`·`story-lv2-lion-and-mouse`·`story-lv3-emperor-new-clothes`·`story-lv4-secret-garden`·`story-lv5`·`story-lv6`·`story-lv7-phantom`, 코믹북 `comic-lv1-story11`·`comic-lv2-story12`·`comic-lv3-piper`·`comic-lv4-crusoe`·`comic-lv5-story14`·`comic-lv6`·`comic-lv7-story13`. 목적별 카드 8종(성인 생활영어 Lv.1·Lv.2 2종, 비즈니스 Lv.1~3, 어학시험 OPIc·토익스피킹·IELTS 3종)과 함께 한 그리드에 표시됩니다(총 22종). 카드 배지·제목·하단 링크(`첫 단원 맛보기`)는 같은 규칙으로 통일했습니다.
- "준비 중" 카드는 만들지 않고 그리드 아래 한 줄 안내 바(`.lv-more` — `📖 Level 1~7 각 레벨 대표 1권 맛보기 · 신간 스토리북·코믹북이 계속 추가됩니다`)로만 알립니다. 새 레벨 이미지가 들어오면 `LV_AUTO` 가 `lvBuild()` 를 다시 불러 카드가 자동으로 추가됩니다(레벨 순 정렬, 탭 필터 유지 · 레벨당 1장).
- 카드 이미지: `assets/textbooks/{slug}-1..3.webp`(1280×720) 와 카드용 `{slug}-1-sm.webp` / `{slug}-2-sm.webp`(560×315). 성인 생활영어는 `every-lv1`·`every-lv2` 카드로 분리해 각각 `every-lv1-1..3.webp`·`every-lv2-1..3.webp`를 그대로 씁니다. 어학시험은 시험별 카드(`exam-opic`·`exam-toeic`·`exam-ielts`)로 분리했고, 2026-12-27부터 10유닛 완본(22쪽) 미리보기 `exam-opic-1..3` · `exam-toeic-1..3` · `exam-ielts-1..3`(표지 · Unit 1 실전 테스트 · Unit 1 모범 답변)을 씁니다. 이전 4쪽 시범본 이미지 `exam-1..4.webp` 는 남겨 두었지만 카드에서는 쓰지 않습니다.
- 빈 레벨에 새 자료를 넣을 때: `assets/textbooks/lv-story-{level}-1..3.webp`, `lv-story-{level}-1..2-sm.webp`(코믹북은 `lv-comic-...`) 이름으로 이미지만 바꿔 넣으면 새로고침하는 순간 카드가 열립니다. 빈 레벨 자리에는 1×1 자리표시용 `lv-{kind}-{level}-1-sm.webp` 가 들어 있습니다(404 방지).
- 교재 이미지는 모두 **브랜드 무표기(중립) 판**입니다 — 성인 스토리북은 `downloads/Adult_Story_Book_Vol*_4Part_Neutral_Preview_*.png`, 코믹북 시범본은 `work/comicbook/build_neutral.py` 로 만든 `downloads/ComicBook_Vol1_Story1_Neutral_Preview_*.png`, 정식 코믹북 9권(L1~L7 · 2026-12-21 수령본)은 `work/comicbook/neutralize_2026-12-21.py` 로 원본 PDF 의 브랜드 영역(표지 워드마크·헤더·꼬리말, L2·L3 표지 작가 줄의 `MoreTalk Comic Book`)만 지운 `work/comicbook/neutral_9_2026_12_21/<slug>/pXX.png` 에서 뽑았습니다(표지·p2·마지막 Review 쪽).
- 2026-12-26: 비즈니스 Lv.1 카드(`business-lv1`)를 4쪽 시범본에서 **10유닛 완본(12쪽) 중립 미리보기**로 교체했습니다 — `business-lv1-1..3.webp` = 표지(1쪽) / Unit 1(2쪽) / Unit 10(11쪽), `data-pages="표지|첫 단원|한 장 더"`. 중립 이미지는 `work/biz-lv1/deploy/make_biz_assets.py` 가 `work/biz-lv1/textbook.html` 에서 로고·`MORE TALK`·꼬리말 브랜드 표기만 지워 다시 렌더합니다.
- 2026-12-26(Lv.2): 비즈니스 Lv.2 카드(`business-lv2`)를 4쪽 시범본에서 **10유닛 완본(12쪽) 중립 미리보기**로 교체했습니다 — `business-lv2-1..3.webp` = 표지(1쪽) / Unit 1(2쪽) / Unit 10(11쪽), `data-pages="표지|첫 단원|한 장 더"`. 중립 이미지는 `work/biz-lv2/deploy/make_biz_assets.py` 가 `work/biz-lv2/textbook.html` 에서 로고·`MORE TALK`·꼬리말 브랜드 표기만 지워 다시 렌더합니다.
- 2026-12-26(Lv.3): 비즈니스 Lv.3 카드(`business-lv3`)를 4쪽 시범본에서 **10유닛 완본(12쪽) 중립 미리보기**로 교체했습니다 — `business-lv3-1..3.webp` = 표지(1쪽) / Unit 1(2쪽) / Unit 10(11쪽), `data-pages="표지|첫 단원|한 장 더"`. 중립 이미지는 `work/biz-lv3/deploy/make_biz_assets.py` 가 `work/biz-lv3/textbook.html` 에서 로고·`MORE TALK`·꼬리말 브랜드 표기만 지워 다시 렌더합니다.
- 2026-12-26(생활영어 Lv.3): 성인 생활영어 Lv.3 카드(`every-lv3`)를 새로 추가했습니다 — `every-lv3-1..3.webp` = 표지(1쪽) / Unit 1(2쪽) / Unit 10(11쪽), `data-pages="표지|첫 단원|한 장 더"`. 중립 이미지는 `work/adult-lv3/deploy/make_adult_assets.py` 가 `work/adult-lv3/textbook.html` 에서 로고·`MORE TALK`·꼬리말 브랜드 표기만 지워 다시 렌더합니다. 교재 카드 22 → 23종(목적별 9 + 레벨 14), 과정 소개 문구 성인 생활영어 Lv.1~Lv.3.
- 2026-12-26(생활영어 Lv.1·Lv.2 20유닛): 성인 생활영어 Lv.1·Lv.2 카드(`every-lv1`·`every-lv2`)를 **20유닛 완본(22쪽) 중립 미리보기**로 교체했습니다 — `every-lv1-1..3.webp`·`every-lv2-1..3.webp` = 표지(1쪽, 20 Units) / Unit 1(2쪽) / Unit 20(21쪽), `data-pages="표지|첫 단원|한 장 더"`. 중립 이미지는 `work/adult-lv1-2-20u-deploy/make_adult_assets_20u.py` 가 `work/adult-lv1-20u/textbook.html`·`work/adult-lv2-20u/textbook.html` 에서 로고·`MORE TALK`·꼬리말 브랜드 표기만 지워 다시 렌더합니다. 교재 23종 유지.
- 2026-12-26(생활영어 Lv.3·비즈니스 Lv.1 20유닛): 성인 생활영어 Lv.3·비즈니스 Lv.1 카드(`every-lv3`·`business-lv1`)를 **20유닛 완본(22쪽) 중립 미리보기**로 교체했습니다 — `every-lv3-1..3.webp`·`business-lv1-1..3.webp` = 표지(1쪽, 20 Units) / Unit 1(2쪽) / Unit 20(21쪽), `data-pages="표지|첫 단원|한 장 더"`. 중립 이미지는 `work/adult-lv3-biz-lv1-20u/make_adult_biz_assets_20u.py` 가 `work/adult-lv3-20u/textbook.html`·`work/biz-lv1-20u/textbook.html` 에서 로고·`MORE TALK`·꼬리말 브랜드 표기만 지워 다시 렌더합니다. 교재 23종 유지.
- 2026-12-26(비즈니스 Lv.2·Lv.3 20유닛): 비즈니스 Lv.2·Lv.3 카드(`business-lv2`·`business-lv3`)를 **20유닛 완본(22쪽) 중립 미리보기**로 교체했습니다 — `business-lv2-1..3.webp`·`business-lv3-1..3.webp` = 표지(1쪽, 20 Units) / Unit 1(2쪽) / Unit 20(21쪽), `data-pages="표지|첫 단원|한 장 더"`. 중립 이미지는 `work/biz-lv2-3-20u/make_biz_assets_20u.py` 가 `work/biz-lv2-20u/textbook.html`·`work/biz-lv3-20u/textbook.html` 에서 로고·`MORE TALK`·꼬리말 브랜드 표기만 지워 다시 렌더합니다. 교재 23종 유지.
- 2026-12-27(어학시험 3권 10유닛 완본): OPIc·토익스피킹·IELTS 카드 3장을 4쪽 시범본에서 **10유닛 완본(22쪽) 중립 미리보기**로 교체했습니다 — `exam-opic-1..3.webp`·`exam-toeic-1..3.webp`·`exam-ielts-1..3.webp` = 표지(1쪽) / Unit 1 실전 테스트(2쪽) / Unit 1 모범 답변(3쪽), `data-pages="표지|첫 단원|모범 답변"`. 중립 이미지는 `work/exam-deploy/make_exam_assets.py` 가 각 textbook.html 에서 워드마크·한글 브랜드 표기만 지워 다시 렌더합니다. 교재 23종 유지.
- 2026-12-28(프리토크 20주제): `freetalk-20` 카드(**성인 생활영어 · 프리토크** / `Free Talk · 20 Topics`)를 `성인 생활영어 Lv.3` 바로 뒤에 추가했습니다 — `freetalk-20-1..3.webp` = 표지(1쪽) / Topic 01 학생 화면 `Morning Person vs. Night Owl`(2쪽) / `Practice & Upgrade`(3쪽), `data-pages="표지|첫 주제|실전 연습"`, `data-srcs` 3장, `TB_TARGET["freetalk-20"]` 추가. 중립 이미지는 `work/freetalk-deploy/make_freetalk_previews.py` 가 `work/freetalk-20/freetalk_20_topics.html` 에서 워드마크·`모어톡 자체 제작` 배지·`© More Talk` 꼬리말만 중립 문구로 바꿔 렌더합니다. 교재 카드 23 → 24종(목적별 10 + 레벨 14). `src/index.template.html` 의 어학시험 3장·`TB_TARGET` 도 `index.html` 과 동기화했습니다.
- 2026-12-28(스토리북·코믹북 14권 첫 단원 전체 · 중립): 대표 14권(스토리북 7 + 코믹북 7)을 '표지 + 첫 단원 전체'로 늘렸습니다 — 스토리북 5장(표지 · BEFORE YOU READ · PART 1 READ 1 · PART 1 READ 2 · PART 1 CHECK IN), 코믹북 6장(표지 · SCENE 1~4 · CHECK IN Part 1). 중립 처리는 스토리북 `work/new25_review/make_neutral_and_previews.py`, 코믹북 `work/comicbook/neutralize_2026-12-21.py` 함수를 재사용했습니다(`work/unit1_preview/make_unit1_previews.py`). 페이저에 `{i} / {N}` 배지(`#tbCounter`) 추가, `data-pages` 라벨 상한 3→8, 모바일(≤680px)은 숫자 도트(36px). 10권(every·business·freetalk·exam)은 Unit 1·Topic 01이 이미 전체라 변경 없음.
- 수강료 상단(`#pricing .section-head`): 1줄 안내 + 3열 표(`.tuition-table` — 수업 횟수 | 4주 총 횟수 | 변경·보강) + 1줄 안내(`.tuition-note`). 값: 주1회→4회→1회, 주2회→8회→2회, 주3회→12회→3회, 주5회→20회→4회. 스타일은 `src/styles-overrides.css` 끝에 있습니다.

### DJ Tutor 미니노트 — 매일 갱신 주제 (공용 데이터)

- 데이터 원본은 `moretalk-web/study/sets/topics.json` (`schema: moretalk.daily-topics.v1`) — 매일 08:30 갱신되는 주제 세트 01~08을 그대로 내보낸 **두 사이트 공용 한 벌**입니다.
- `src/config.json` 의 `study_data_url` 이 그 주소를 가리키고(→ `{{STUDY_DATA_URL}}`), 홈페이지 `#study` 의 `study-live` 블록이 이 JSON을 fetch 해 목록을 그립니다.
- 성인 사이트에 맞지 않는 세트는 `src/config.json` 의 `study_adult_exclude_ids` (한 곳)에서 관리합니다 — 지금은 `["junior"]` (07 주니어·기초 생활 영단어). 나머지 주제는 같은 회차·같은 표현입니다.
- 나중에 만들 DJ Tutor `/study/` 상세 페이지도 같은 공용 JSON을 그대로 읽으면 됩니다.
- `study/index.html`(DJ Tutor 미니노트)은 런타임에 같은 JSON을 fetch 해 `study_adult_exclude_ids` 를 제외하고 그립니다. `dailyLatest` 는 "오늘 업데이트" 배지·배너로 강조합니다. `?set=daily`, `?set=<id>&day=<n>` 링크로 특정 회차를 바로 열 수 있고, 진행 상황(스탬프·체크)과 설정은 `localStorage` 의 `djtutor_study_v1` · `djtutor_study_prefs_v1` 에 따로 저장합니다(모어톡 미니노트와 분리).

## 배포

Vercel 정적 사이트로 호스팅합니다 (`vercel.json` 의 `cleanUrls: true`).
GitHub `kimmy-eng/dajeong-web` 에 푸시하면 Vercel 프로젝트가 자동으로 배포합니다.

## 주의 (2026-12-19 결정)

- **성인 대상**: 초·중등·어린이·공부방·파닉스·키즈 관련 표현과 교재는 넣지 않습니다.
- **'전용' 단어 금지** (2026-12-19 Kimmy님 확정): 사이트 어디에도 "전용"이라는
  단어를 쓰지 않고, 대표 문구는 "성인 1:1 화상영어"입니다.
  단, **커리큘럼 06번 `그룹 회화 (2:1)` 카드만은 예외**로 2:1 표기를 씁니다(2026-12-21 Kimmy님 지시 — 강동송파교육지원청에 신고한
  평생교육 과정 `[별첨 2] 학습비 내역서`의 6개 과정 `그룹 회화 수업`과 홈페이지 커리큘럼을 맞추기 위함). 히어로 등 나머지 영역은
  "성인 1:1 화상영어" 문구를 그대로 유지합니다.
- 금지 문구: `누구나 무료`, `전액 무료`, `내일배움카드 사용 가능`.
- 시설 신고증의 교육과정·학습비와 홈페이지 강좌·수강료 표를 일치시켜 두었습니다.
  도메인 변경 시 천안교육지원청 시설 변경신고가 필요합니다.
