# 01. 메인 페이지 발표 정리 (B 담당)

> 줄 번호는 최종 main 기준 (`backend/` 아래 경로)
> 발표 방식: 웹 스크린샷 + 옆에 설명 → VS Code로 해당 코드 설명

---

# ✅ 첫 슬라이드: 머리글·바닥글 (모든 화면 공통)

**한 줄 요약:** 머리글과 바닥글은 `templates/index.html` **한 파일에만** 있고, 모든 화면이 이 파일을 이어받아(`{% extends "index.html" %}`) 똑같이 나온다.
→ 한 번 고치면 메인·지도·대시보드·로그인 화면에 전부 적용됨

**설명 순서:** ① 로고 → ② 마우스를 올리면 바뀌는 효과 → ③ ☰ 메뉴 펼치기 → ④ 바닥글

**사용되는 파일 3개**

| 파일 | 역할 |
|---|---|
| `templates/index.html` | 머리글·바닥글의 **뼈대(HTML)** |
| `static/css/main.css` | 모양과 **마우스를 올렸을 때 변화(CSS)** |
| `static/js/header.js` | ☰ 메뉴 **열고 닫기(JS)** |

(+ 색 이름 `--accent`, `--green-700` 같은 변수는 팀 공용 `static/css/binjip.css` 9~33줄)

---

## ① 메인 로고 — 좌표로 그린 집 + 누르면 첫 화면으로

**📸 스크린샷:** 머리글 왼쪽 로고 "⌂⌂ 빈집을 잇다" 확대

**🗣 설명할 말:**
"로고의 집 두 채는 이미지 파일이 아니라 **좌표를 선으로 이어서 그린 그림(SVG)**이에요. 빈집 두 채를 선으로 **잇는** 모양이라 '빈집을 잇다'를 그림으로 표현했어요. 로고를 누르면 어느 화면에서든 첫 화면으로 돌아가요."

**💻 코드 1 — `templates/index.html` 16–20줄**
```html
<a class="home-brand" href="{{ url_for('main.index') }}">
  <svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path d="M3 17 L11 10 L19 17 V28 H3 Z"/>
    <path d="M19 22 H25"/>
    <path d="M23 18 L28 14 L33 18 V28 H23"/>
  </svg>
  빈집을 <em>잇다</em>
</a>
```
(실제 파일에서는 17줄에 `<svg …>`, 18줄에 `<path>` 3개 + `</svg>` + 주석 `<!-- 이미지가 아닌 점을 이어 선을 만든것.-->`, 19줄에 글자)

- **`<svg viewBox="0 0 34 34">`** : 가로 34 × 세로 34 칸짜리 **좌표판**을 만든다
- **`<path d="...">`** : 좌표를 순서대로 이어 선을 그린다

  | 코드 | 그리는 것 |
  |---|---|
  | `M3 17 L11 10 L19 17 V28 H3 Z` | **왼쪽 큰 집** (지붕 꼭대기 11,10 → 벽 → 바닥 → 닫기) |
  | `M19 22 H25` | 두 집을 **잇는 가로선** |
  | `M23 18 L28 14 L33 18 V28 H23` | **오른쪽 작은 집** |

  - `M` 펜을 그 좌표로 옮김 / `L` 그 좌표까지 선 / `V` 세로로 / `H` 가로로 / `Z` 시작점으로 닫음
- **`fill="none"`** : 속은 칠하지 않고 **선만** 그림
- **`stroke="currentColor"`** : 선 색 = **글자색과 같은 색** → 메인 2페이지(사진 위)에서 머리글 글자가 흰색이 되면 집도 같이 흰색
- **`href="{{ url_for('main.index') }}"`** : 로고를 누르면 `main.index` 함수의 주소(`/`)로 이동
  - `url_for`는 주소를 직접 쓰지 않고 **함수 이름으로** 주소를 만들어 줌 → 주소가 바뀌어도 링크가 안 깨짐

**💻 코드 2 — `/` 주소를 받는 곳: `routes/main.py` 23–25줄**
```python
@bp.get("/")
def index():
    return render_template("main.html", top=popular_regions())
```
- 로고 클릭 → `/` 요청 → 이 함수가 메인 화면(`main.html`)을 보여 줌

**💻 코드 3 — 로고 모양: `static/css/main.css` 35–41줄**
- 35–38줄 `.home-brand` : 그림과 글자를 가로로 나란히(`display: flex`), 글자 19px 굵게
- 39줄 `.home-brand svg { width: 26px; height: 26px; }` : 34칸 좌표판을 **26px 크기로** 보여 줌
- 40줄 `.home-brand em { color: var(--accent); }` : '잇다'만 **주황색**
- 41줄 : 사진 위(2페이지)에서는 '잇다'가 연한 주황

---

## ② 마우스를 올리면 바뀌는 효과 (빈집 찾기 · 대시보드 · 내 찜 · 로그인/회원가입)

**📸 스크린샷 2장:** 평소 머리글 / "빈집 찾기"에 마우스를 올린 머리글(주황 글자 + 밑줄)
(가능하면 "로그인/회원가입"에 올린 모습도: 연한 초록 배경)

**🗣 설명할 말:**
"메뉴에 마우스를 올리면 글자가 주황색으로 바뀌고 아래에 밑줄이 그어져요. 지금 보고 있는 화면의 메뉴에는 밑줄이 계속 남아 있어서 내가 어디 있는지 알 수 있어요. 로그인 버튼은 배경이 연한 초록으로 바뀌어요. 전부 CSS의 `:hover`로 만들었어요."

**💻 코드 1 — 메뉴 3개 HTML: `templates/index.html` 22–26줄**
```html
<nav class="hdr-nav" aria-label="주요 메뉴">
  <a href="{{ url_for('houses.map_page') }}" {% if request.endpoint == 'houses.map_page' %}aria-current="page"{% endif %}>빈집 찾기</a>
  <a href="{{ url_for('trends.dashboard') }}" ...>대시보드</a>
  <a href="{{ url_for('mypage.saved_page') }}" ...>내 찜</a>
</nav>
```
- `{% if request.endpoint == 'houses.map_page' %}aria-current="page"{% endif %}`
  → **지금 보는 화면이 빈집 찾기면** 이 링크에 "현재 페이지" 표시를 붙임 (서버의 Jinja가 판단)

**💻 코드 2 — 마우스를 올렸을 때: `static/css/main.css` 44–55줄**
```css
.hdr-nav a {                 /* 44–48줄: 평소 모습 */
  position: relative; ...
  color: inherit; font-size: 16px; font-weight: 700;
  transition: color .2s;       /* 색이 0.2초 동안 부드럽게 바뀜 */
}
.hdr-nav a::after {          /* 49–52줄: 밑줄 (평소엔 숨김) */
  content: ""; position: absolute; left: 0; right: 0; bottom: 2px; height: 2px;
  background: currentColor;
  transform: scaleX(0);        /* 가로 길이 0 = 안 보임 */
  transition: transform .2s;
}
.hdr-nav a:hover { color: var(--accent); }                                     /* 53줄: 올리면 주황 글자 */
.hdr-nav a:hover::after, .hdr-nav a[aria-current="page"]::after { transform: scaleX(1); }  /* 54줄: 밑줄 펼치기 */
```
- **`:hover`** = "마우스를 올렸을 때"
- **`::after`** = 글자 뒤에 **가짜 요소**를 하나 만들어 밑줄로 사용 (HTML에 밑줄 태그가 따로 없음)
- **`transform: scaleX(0)` → `scaleX(1)`** = 가로 길이 0에서 100%로 → 밑줄이 **가운데서 양옆으로 펼쳐지는** 효과
- **`transition: .2s`** = 갑자기 바뀌지 않고 0.2초 동안 부드럽게
- **54줄 뒷부분 `a[aria-current="page"]::after`** = 코드 1에서 붙인 "현재 페이지" 표시가 있으면 마우스가 없어도 **밑줄 유지**
- 56줄 `@media (max-width: 860px) { .hdr-nav { display: none; } }` = 화면이 좁으면 메뉴 3개를 숨기고 ☰ 메뉴로만

**💻 코드 3 — 로그인/회원가입 버튼: `index.html` 29–33줄 + `main.css` 60–67줄**
```html
{% if me.member_id %}
  <a class="hdr-btn" href="...mypage">{{ me.nickname }}님</a>
{% else %}
  <a class="hdr-btn" href="...login">로그인/회원가입</a>
{% endif %}
```
```css
.hdr-btn { border: 1px solid var(--green-700); border-radius: 10px; color: var(--green-700); background: var(--surface); transition: background .2s, ...; }
.hdr-btn:hover { background: var(--green-100); }   /* 67줄: 올리면 연한 초록 배경 */
```
- 로그인하면 이 버튼이 **"○○님"**으로 바뀜 (로그인 정보는 `app.py` 25–34줄이 모든 화면에 `me`로 넘겨줌)
- ☰ 버튼도 올리면 연한 회색 배경 (`main.css` 72줄)

---

## ③ ☰ 메뉴를 누르면 펼쳐지는 메뉴

**📸 스크린샷:** ☰를 눌러 메뉴가 펼쳐진 화면 (오른쪽 위 ✕, 흰 카드에 로그인/회원가입 · 모든 메뉴 · 빈집 찾기 · 내 찜(로그인 필요) · 대시보드)

**🗣 설명할 말:**
"☰를 누르면 오른쪽 위에 메뉴 카드가 펼쳐지고 아이콘이 ✕로 바뀌어요. 메뉴 바깥을 누르거나 Esc 키를 누르면 닫혀요. 로그인 안 했을 때는 '내 찜' 옆에 '로그인 필요'가 보여요."

**💻 코드 1 — 버튼과 메뉴 HTML: `templates/index.html` 35–66줄**
```html
<button class="hdr-menu-btn" id="hdrMenuBtn" aria-expanded="false" aria-controls="hdrMenu" aria-label="메뉴 열기">
  <svg class="icon-open">…☰ 세 줄…</svg>
  <svg class="icon-close">…✕…</svg>
</button>

<nav class="hdr-menu" id="hdrMenu" aria-label="전체 메뉴" hidden>   <!-- hidden = 처음엔 숨김 -->
  {% if me.member_id %} 닉네임님 + 로그아웃 {% else %} 로그인/회원가입 큰 버튼 {% endif %}
  <p class="hdr-menu-label">모든 메뉴</p>
  <ul>
    <li><a href="…map_page">빈집 찾기</a></li>
    <li><a href="…saved_page">내 찜{% if not me.member_id %}<small>로그인 필요</small>{% endif %}</a></li>
    <li><a href="…dashboard">대시보드</a></li>
  </ul>
</nav>
```
- 35–39줄: ☰ 버튼. 안에 **☰ 그림과 ✕ 그림이 둘 다** 들어 있고 CSS가 하나만 보여 줌
- 41줄 `hidden`: 메뉴는 **처음에 숨겨진 상태**
- 42–52줄: 로그인 여부에 따라 맨 위가 "로그인/회원가입 버튼" 또는 "닉네임님 + 로그아웃"
- 57줄: 로그인 안 했으면 '내 찜' 옆에 "로그인 필요"
- (60–64줄 '공무원 인증'·'회원 관리'는 팀원이 추가한 메뉴 — 로그인한 일반 회원/관리자에게만 보임)

**💻 코드 2 — 열고 닫기: `static/js/header.js` (23줄 전체)**
```javascript
var btn  = document.getElementById("hdrMenuBtn");   // 4줄: ☰ 버튼
var menu = document.getElementById("hdrMenu");      // 5줄: 메뉴 카드

function setOpen(open) {                            // 8–12줄: 열기/닫기 한곳에서
  btn.setAttribute("aria-expanded", open ? "true" : "false");
  btn.setAttribute("aria-label", open ? "메뉴 닫기" : "메뉴 열기");
  menu.hidden = !open;                              // 숨김 해제 = 펼치기
}

btn.addEventListener("click", function () {          // 14–16줄: ☰ 누르면 반대로
  setOpen(btn.getAttribute("aria-expanded") !== "true");
});
document.addEventListener("click", function (e) {    // 17–19줄: 바깥을 누르면 닫기
  if (!menu.hidden && !menu.contains(e.target) && !btn.contains(e.target)) setOpen(false);
});
document.addEventListener("keydown", function (e) {  // 20–22줄: Esc 누르면 닫기
  if (e.key === "Escape" && !menu.hidden) { setOpen(false); btn.focus(); }
});
```
- **`getElementById`** = HTML의 `id="hdrMenuBtn"`, `id="hdrMenu"`를 찾아옴 → **HTML id와 JS가 이름으로 연결**
- **`addEventListener("click", …)`** = "누르면 이 일을 해라"
- **`aria-expanded`** = 메뉴가 열렸는지(`true`/`false`) 기록 → 화면 읽기 프로그램도 알 수 있고, CSS가 이 값으로 아이콘을 바꿈
- **`menu.contains(e.target)`** = 누른 곳이 메뉴 안인지 확인 → 메뉴 안을 누를 땐 안 닫힘

**💻 코드 3 — ☰ ↔ ✕ 바꾸기, 카드 모양: `static/css/main.css`**
```css
.hdr-menu-btn .icon-close, .hdr-menu-btn[aria-expanded="true"] .icon-open { display: none; }   /* 74줄 */
.hdr-menu-btn[aria-expanded="true"] .icon-close { display: block; }                           /* 75줄 */
```
- JS가 `aria-expanded="true"`로 바꾸면 → CSS가 ☰를 숨기고 ✕를 보여 줌 (**JS는 값만 바꾸고 모양은 CSS가 담당**)
- 83–89줄 `.hdr-menu` : 버튼 바로 아래 오른쪽에 붙는 흰 카드 (`position: absolute; top: calc(100% + 10px); right: 0;`, 둥근 모서리, 그림자)
- 90줄 `.hdr-menu[hidden] { display: none; }` : 숨김 상태면 안 보이게
- 91–96줄 `.hdr-menu-primary` : 진한 초록 "로그인/회원가입" 큰 버튼
- 117줄 `.hdr-menu li a:hover` : 메뉴 항목에 올리면 연한 회색 배경

---

## ④ 바닥글 — 소속 · 팀 · 이메일

**📸 스크린샷:** 메인 2페이지 아래쪽 바닥글 (또는 대시보드 화면 아래쪽 바닥글)

**🗣 설명할 말:**
"바닥글에는 소속·팀·이메일을 넣었어요. 머리글과 같이 `index.html` 한 곳에 있어서 모든 화면에 똑같이 나와요. 다른 화면에서는 본문 아래에 있고, 메인에서는 스크롤해서 2페이지가 될 때 사진 위로 나타나요. 이메일을 누르면 메일 쓰기 창이 열려요."

**💻 코드 1 — HTML: `templates/index.html` 77–89줄**
```html
<footer class="site-foot">
  <p><span>소속</span>에이콘 아카데미</p>
  <p><span>팀</span>3팀 : 빈집을 '잇다'</p>
  <div><span>이메일</span>
    <ul class="site-foot-mails">
      … (메일 링크)
    </ul>
  </div>
</footer>
```
- **`<footer>`** = "이 부분은 바닥글"이라는 뜻의 태그
- **`href="mailto:…"`** = 누르면 그 주소로 **메일 쓰기 창**이 열림
- 위치: `{% block main %}`(본문, 71–75줄) **바로 아래** → 어떤 화면이든 본문 다음에 바닥글

**💻 코드 2 — 배치: `static/css/main.css` 210–220줄**
```css
.site-foot {
  display: grid; grid-template-columns: 1fr auto 1fr;   /* 3칸: 왼쪽 소속 | 가운데 팀 | 오른쪽 이메일 */
  border-top: 1px solid var(--border-strong);           /* 위쪽 구분선 */
  font-size: 13px; color: var(--text-sub);
}
.site-foot p:nth-child(2) { text-align: center; }        /* 216줄: 두 번째(팀) 가운데 */
.site-foot > :nth-child(3) { text-align: right; }        /* 217줄: 세 번째(이메일) 오른쪽 */
.site-foot-mails { display: grid; grid-template-columns: repeat(2, auto); }   /* 218줄: 이메일 2개씩 두 줄 */
```
- **`grid-template-columns: 1fr auto 1fr`** = 칸을 3개로 나눔 → 소속/팀/이메일이 왼쪽·가운데·오른쪽
- **`:nth-child(2)`** = "두 번째 자식" → 팀을 가운데 정렬

**💻 코드 3 — 화면 맨 아래에 붙이기: `main.css` 223–224줄**
```css
body:not(.home) { min-height: 100vh; display: flex; flex-direction: column; background: var(--surface); }
body:not(.home) > main { flex: 1; }
```
- 메인이 아닌 화면에서 내용이 짧아도, 본문(`main`)이 **남는 공간을 다 차지**(`flex: 1`)해서 바닥글이 화면 **맨 아래**로 밀려남

**💻 코드 4 — 메인에서만 다르게: `main.css` 226–232줄**
```css
.home .site-foot { position: fixed; bottom: 0; opacity: var(--r); visibility: hidden; }
.home.is-about .site-foot { visibility: visible; }
```
- 메인에서는 화면 아래에 **고정**(`fixed`)하고, 처음엔 숨김
- 스크롤해서 2페이지가 되면(`--r` 값이 0→1) **서서히 나타남** (스크롤 값은 `static/js/main.js` 92–94줄이 넘겨줌)
- 좁은 화면(휴대폰)에서는 3칸 → 1칸으로 세로 정렬 (`main.css` 245–248줄)

---

## 첫 슬라이드 핵심 정리 (마무리 멘트용)
1. 머리글·바닥글은 **`index.html` 한 곳**에 있고 모든 화면이 이어받는다
2. 로고는 **좌표를 이은 SVG** — 빈집 두 채를 잇는 모양, 누르면 `/`(메인)
3. 마우스 효과는 **CSS `:hover` + `transition`** (밑줄은 `::after` + `scaleX`)
4. ☰ 메뉴는 **JS가 `hidden`·`aria-expanded` 값만 바꾸고, 모양은 CSS가 담당**
5. 바닥글은 **grid 3칸**, 메인에서는 2페이지와 함께 나타남

---
---

# 📎 참고: 이전 정리 (발표 범위에서 뺀 부분, 질문 대비용)

## 슬라이드 1. 메인 화면의 버튼과 이동

**📸 스크린샷:** 첫 번째 화면(CONNECT + 집 사진) 전체. 버튼마다 번호 붙이기

| 번호 | 버튼 | 누르면 | 비고 |
|---|---|---|---|
| ① | 빈집을 잇다 (로고) | 메인 `/` | 어느 화면에서든 메인으로 |
| ② | 빈집 찾기 | 지도 `/map` | 지도 화면에 있으면 밑줄 표시 |
| ③ | 대시보드 | `/dashboard` | 누구나 볼 수 있음 (D 담당) |
| ④ | 내 찜 | `/saved` | **로그인 필요**. 안 했으면 로그인 화면으로 |
| ⑤ | Search Houses | 지도 `/map` | 메인의 대표 버튼 |

**🗣 설명할 말:**
"메인은 사용자가 처음 들어오는 입구예요. 어느 버튼을 눌러도 결국 빈집 찾기 지도로 이어지게 했어요."

**💻 VS Code에서 보여 줄 코드**
- `templates/index.html` **21–25줄**: 바로가기 3개
  - `url_for('houses.map_page')`처럼 **주소를 직접 쓰지 않고 함수 이름으로 연결** → 주소가 바뀌어도 링크가 안 깨짐
  - 22줄 `{% if request.endpoint == 'houses.map_page' %}aria-current="page"` → "지금 보는 화면에 밑줄"
- `templates/main.html` **23–26줄**: Search Houses 버튼
- `routes/main.py` **23–25줄**: `/` 주소가 오면 `main.html`을 보여 주는 코드

**🏠 ① 로고 '빈집을 잇다' 앞의 집 그림**

이미지 파일이 아니라 **HTML 안에 코드로 직접 그린 그림(SVG)** → `static/img/` 폴더에는 없음

- 위치: `templates/index.html` **16–19줄** (17줄의 `<svg>…</svg>`가 집 그림, 18줄이 글자)
  ```html
  <a class="home-brand" href="{{ url_for('main.index') }}">
    <svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17 L11 10 L19 17 V28 H3 Z"/><path d="M19 22 H25"/><path d="M23 18 L28 14 L33 18 V28 H23"/></svg>
    빈집을 <em>잇다</em>
  </a>
  ```
- 그림 코드 읽는 법 (`<path d="...">` = 점을 이어 선을 그려라)

  | 코드 | 그리는 것 |
  |---|---|
  | `M3 17 L11 10 L19 17 V28 H3 Z` | **왼쪽 큰 집** (지붕 꼭대기 → 벽 → 바닥 → 닫기) |
  | `M19 22 H25` | 두 집을 **잇는 가로선** |
  | `M23 18 L28 14 L33 18 V28 H23` | **오른쪽 작은 집** |

  - `M` = 펜을 그 위치로 옮김 / `L` = 그 점까지 선 / `V` = 세로로 / `H` = 가로로 / `Z` = 시작점으로 닫음
- **발표 포인트:** "빈집 두 채를 선으로 **잇는** 모양 → 서비스 이름 '빈집을 잇다'를 그림으로 표현한 로고"
- 색: `stroke="currentColor"` = 글자색과 같은 색으로 선을 그림
  → 평소엔 검정, 메인 2페이지(사진 위)에서 머리글 글자가 흰색이 되면 **집 그림도 같이 흰색**
- 크기: `static/css/main.css` **39줄** `.home-brand svg { width: 26px; height: 26px; }`
- '잇다' 주황색: `static/css/main.css` **40줄** (`.home-brand em`), 사진 위에서는 41줄의 연한 주황
- 참고: 팀 처음 뼈대 `templates/base.html` 15줄에 있던 로고를 새 머리글(`index.html`)로 옮겨 온 것

**💡 "내 찜"이 로그인 화면으로 가는 이유:**
A 담당 `routes/mypage.py` 82–83줄에 `@login_required`가 붙어 있음 (`routes/auth.py` 32–40줄).
로그인 안 했으면 로그인 화면으로 보냄 → "A가 만든 권한 검사와 연결된다"고만 말하면 됨

---

## 슬라이드 2. 로그인하면 머리글이 바뀐다 ⭐ (데이터 연동 설명하기 좋은 곳)

**📸 스크린샷 2장 나란히:** 로그인 전("로그인/회원가입" 버튼) / 로그인 후("○○님" 버튼)
☰ 메뉴를 펼친 화면도 하나 있으면 좋음

**🗣 설명할 말:**
"로그인하면 버튼이 내 닉네임으로 바뀌어요. 이 닉네임은 DB의 회원 정보를 로그인할 때 세션에 저장해 둔 걸 꺼내 쓰는 거예요.
공무원 계정이면 메뉴에 '관리 대시보드'가 하나 더 생겨요."

**🔗 데이터가 흘러가는 순서**
```
① member 테이블 (member_id, nickname, role)
② 로그인 성공 → 세션에 저장                 routes/auth.py 186줄 (A 담당)
③ 모든 화면에 'me' 값으로 전달              app.py 25–34줄 (inject_common)
④ 머리글이 me 값으로 버튼을 바꿈            templates/index.html 28–32줄
```

**💻 VS Code에서 보여 줄 코드**
- `app.py` **25–34줄**: `@app.context_processor`
  - 세션의 `member_id`, `nickname`, `role`을 **모든 템플릿에 `me`라는 이름으로** 넘겨줌
  - 그래서 화면마다 따로 DB를 조회하지 않아도 머리글이 로그인 상태를 앎
- `templates/index.html` **28–32줄**
  ```html
  {% if me.member_id %}
    <a class="hdr-btn" href="...mypage">{{ me.nickname }}님</a>
  {% else %}
    <a class="hdr-btn" href="...login">로그인/회원가입</a>
  {% endif %}
  ```
- **☰ 메뉴:** `templates/index.html` **34–40줄**(버튼과 메뉴) + `static/js/header.js`(23줄 전체, 열고 닫기)

---

## 슬라이드 3. 스크롤하면 2페이지로 바뀐다

**📸 스크린샷 3장:** 스크롤 처음(작은 덩어리) → 중간(사진이 커지는 중) → 끝(ABOUT 화면)
(중간 화면을 하나 더 찍으면 변화가 잘 보임)

**🗣 설명할 말:**
"페이지가 넘어가는 대신, 가운데 집 사진이 점점 커져서 화면 전체가 되고 그 위에 우리가 사이트를 만든 이유가 나타나요."

**⚙️ 작동 원리 (3단계로 말하기)**
1. **화면 고정:** 메인 본문은 화면 높이의 3.4배로 길고, 그동안 화면은 제자리에 붙어 있음 (`sticky`)
2. **스크롤 진행률 계산:** 얼마나 내렸는지를 0~1로 계산
   - 0~50% 구간: 사진이 커짐
   - 45~75% 구간: ABOUT 글이 나타남
3. **CSS에 전달:** 그 값을 `--g`, `--r`로 CSS에 넘겨서 투명도·위치를 바꿈
   - 덩어리 모양은 점 11개를 이은 곡선(`clip-path`), 스크롤할수록 점들이 바깥으로 퍼짐

**💻 VS Code에서 보여 줄 코드**
- `static/css/main.css` **121–122줄**: `.intro { height: 340vh }`, `.stage { position: sticky }`
- `static/js/main.js` **60–61줄**: 구간 나누기 (`p / .5`, `(p - .45) / .3`)
- `static/js/main.js` **92–95줄**: CSS로 값 넘기기, 머리글 흰 글자로 바꾸기
- `static/css/main.css` **188줄**: `opacity: var(--r)` (ABOUT 글이 서서히 나타남)

**참고:** DB 데이터가 없는 **화면 효과**라 발표 주제(버튼·데이터 연동)에서 조금 벗어남 → 1분 안으로 짧게

---

## 슬라이드 4. 2페이지 — ABOUT, Explore All Houses, 바닥글

**📸 스크린샷:** 두 번째 화면(ABOUT + 바닥글)

**🗣 설명할 말:**
- "ABOUT에는 사이트를 만든 이유를 담았어요 (제안서의 문제의식)."
- "Explore All Houses도 지도로 연결돼요."
- "바닥글은 공통 틀(`index.html`)에 있어서 모든 화면에 똑같이 나와요."

**💻 VS Code에서 보여 줄 코드**
- `templates/main.html` **55–58줄**: Explore All Houses → `/map`
- `templates/index.html` **76–88줄**: 바닥글 (소속, 팀, 이메일)

**⚠️ "이번 주 인기 지역 TOP 3" 자리 — 말할지 정하기**
- `templates/main.html` **49–53줄**에 TOP 3를 보여 주는 자리가 있음
- `routes/main.py` **4–20줄**이 D 담당의 `top_regions()`를 불러옴
- 그런데 최종 코드의 `trends.py`에는 이 함수가 없어서 **지금 화면에는 안 나옴** (함수가 없어도 메인이 깨지지 않게 막아 둠)
- 굳이 말하지 않거나, 질문이 나오면:
  "D의 함수와 연결하는 자리를 만들어 두었고, 없을 때도 메인이 뜨도록 처리했다"

---

## 정리: 메인에서 꼭 말할 핵심 3가지
1. **모든 버튼은 결국 빈집 찾기 지도로 이어진다** (`url_for`로 연결)
2. **로그인 상태는 member → 세션 → `app.py`의 `me` → 머리글로 흐른다** (데이터 연동 포인트)
3. **스크롤 효과는 sticky + 진행률 → CSS 변수** (짧게)
