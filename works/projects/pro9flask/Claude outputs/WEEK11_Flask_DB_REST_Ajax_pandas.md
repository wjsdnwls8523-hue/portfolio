> ⚠️ **이 문서의 `📂` `📍` 표시와 아래 메모·파일 색인은 정리용 참고입니다. 네이버 블로그에 올릴 때는 지우세요.**
> - `📂`은 "이 코드가 어느 폴더의 어느 파일 것인지", `📍`은 "그 파일의 몇 행인지"를 적은 **개인용 태그**예요. 코드 블록이 원본 그대로인지, 골라서 줄인 건지도 `📂` 줄에 적었습니다. 폴더 이름은 프로젝트 폴더(`fpro10db` … `fpro_pandas_iris`) 기준입니다.
> - **비밀 값은 코드 블록에서 바꿔 적었어요.** DB 비밀번호 기본값은 `"***"`로, `app.secret_key`의 실제 값은 `"여기에_비밀키"`로 바꿨습니다. 코드에 DB 접속 정보(주소·포트·사용자·DB 이름)가 기본값으로 박혀 있는 부분은 그대로 두었으니, 공개하기 싫으시면 코드 블록에서 지워 주세요. `.env` 파일은 폴더에서 보이지 않았고, 열어 보지도 않았습니다.
> - **DB는 진짜 MariaDB가 아니라 임시로 만든 SQLite 대역으로 확인했습니다.** 제 작업 환경에는 MariaDB가 없어서, `pymysql`이 하던 일을 SQLite로 흉내 내는 가짜 모듈을 만들어 돌렸어요. 쿼리 문법(`%s`, `year()`)이 통하도록 맞췄고 **데이터도 제가 만든 가짜 값**(직원 5명, 상품 3개)이라서, 글에는 **결과의 "값"** 대신 **동작(오류가 나는지, 몇 줄이 나오는지)** 만 적었어요. 실제 MariaDB에서 숫자가 다르게 나와도 정상입니다.
> - `fprodbquiz` 폴더에는 `static` 폴더가 **보이지 않았습니다.** 그래서 차트 이미지(`static/image/buser_pay.png`)는 확인하지 못했고, 아래 06의 삽질에도 그 이야기를 적었어요. 이미 만들어 두셨다면 그 부분만 고쳐 주세요.
> - **"오늘의 삽질"은 직접 겪은 일이 아니라, 코드를 읽고 실행해 보고 발견한 것**이에요. **"🐸 느낀 점"** 도 코드를 보고 쓴 초안이니 실제와 다르면 고쳐 쓰세요. 읽기만 하고 실행으로는 확인하지 못한 항목은 본문에 "읽다가 든 생각"이라고 따로 적었습니다.
> - 앞쪽 절반(`fpro1`~`fpro9cart`)은 **WEEK 10**에 있어요.

> 📂 **파일 → 글의 어느 부분 → 한 줄 역할** (나만 보는 색인)
>
> | 글의 부분 | 폴더 / 파일 | 한 줄 역할 |
> |---|---|---|
> | 01 | `fpro10db/app.py` | `pymysql`로 상품(`sangdata`) 목록·추가·수정·삭제 (서버 렌더링) |
> | 01 | `fpro10db/static/validate_add.js` | 추가 폼의 클라이언트 입력 검사 |
> | 01 | `fpro10db/templates/list.html`, `form_add.html`, `form_edit.html` | 목록·추가·수정 화면, `flash` 메시지 표시 |
> | 02 | `fpro11guestbook/app.py`, `templates/main.html`, `add.html`, `edit.html` | 방명록 CRUD + `LIKE` 검색 |
> | 03 | `fpro12login/app.py`, `templates/login.html`, `jikwonlist.html`, `gogek_list.html` | 직원 로그인(`session`) + 로그인해야 보이는 직원·고객 목록 |
> | 04 | `fpro13rest/app.py`, `static/js/app.js`, `static/css/style.css`, `templates/index.html` | 첫 REST API(`GET /api/friend`)와 `fetch` |
> | 04 | `fpro14rest_ajax/app.py`, `templates/main.html`, `show3.html`, `show4.html` | 상품 JSON API를 `fetch` / `axios`로 읽어 table 출력 |
> | 05 | `fpro15rest_crud/app.py`, `db.py`, `static/js/myapp.js`, `templates/index.html` | GET·POST·PUT·DELETE로 만든 REST CRUD |
> | 05 | `fpro16rest_select/app.py`, `db.py`, `static/js/app.js`, `templates/index.html` | 직원·부서 조회 REST API 4개 |
> | 06 | `fprodb/app.py`, `templates/index.html`, `dbshow.html` | DB 결과를 `pandas`로 통계(`groupby`, `crosstab`)해서 table 출력 |
> | 06 | `fprodbquiz/app.py`, `chart.py`, `templates/index.html`, `dbshow.html` | 위 예제에 연봉 합계·최고 연봉자·비율 + 차트 추가 |
> | 06 | `fpro_pandas_iris/app.py`, `templates/main.html`, `show.html`, `show2.html`, `static/images/fpro_pandas.png` | iris 데이터의 파이 차트: 이미지 vs `Chart.js` |

---

# WEEK 11 — Flask와 DB: 서버 렌더링 CRUD부터 REST API, Ajax, pandas 통계까지

안녕하세요, 개구리연구소장 피터입니다 🐸

WEEK 10에서 Flask로 서버를 만들고 쿠키·세션까지 배웠다면, 이번 회차(Flask 2주 중 **뒤쪽 절반**)는 **서버가 DB와 만나는 이야기**예요. WEEK 06에서 Python과 SQL을 연결했던 `pymysql`이 이제 웹 서버 안으로 들어왔습니다. 처음엔 서버가 HTML을 완성해서 보내 주는 방식(서버 렌더링)으로 만들다가, 나중에는 서버가 **JSON만 주고 화면은 JavaScript가 그리는 REST API 방식**으로 넘어갔어요. 마지막은 `pandas`로 통계를 뽑아 table과 차트로 보여 주는 것까지! 분량이 많아서 이번엔 삽질 거리도 많았습니다 ㅋㅋㅋ

## 이번 주에 다룬 것들

- Flask + `pymysql`: DB 연결 함수, `DictCursor`, `commit` / `rollback`, 환경 변수 설정
- 서버 렌더링 CRUD: 목록·추가·수정·삭제, `flash` 메시지, 서버·클라이언트 입력 검사
- `LIKE` 검색과 템플릿의 자동 escape
- 로그인 + `session`으로 접근 제한, Jinja2 `for` – `else`
- REST API: GET·POST·PUT·DELETE, `jsonify`, 상태 코드 400
- `fetch`와 `axios`로 JSON을 받아 table 그리기
- `pandas`로 `groupby`, `crosstab`, `merge`, 그리고 Flask에서 차트 보여 주기(`matplotlib` 이미지 / `Chart.js`)

---

## 01. DB와 연결한 CRUD — 서버가 HTML을 완성해서 보내기

첫 프로젝트는 `sangdata`(상품) 테이블을 **조회·추가·수정·삭제**하는 웹 화면이에요. 먼저 DB에 연결하는 부분부터 보겠습니다.

> 📂 **fpro10db/app.py** — 원본 8~9행, 11~33행 (`import` 일부 생략, 비밀 값은 글에서 바꿔 적음)

```python
from dotenv import load_dotenv
load_dotenv() # .env 파일에 있는 환경변수들을 읽어와서 os.environ에 등록

# ... (중간 생략)

app = Flask(__name__)
app.secret_key = "임의의_긴_문자열" #쿠키 서명용 비밀키

#MariaDB 연결 정보 
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3305"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "***")
DB_NAME = os.getenv("DB_NAME", "test")

def get_conn():
    return pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset="utf8mb4", #오타 수정: urf8mb4 -> utf8mb4 (전 세계 문자(한글 포함) + 이모지까지 처리 가능)
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False
    )
    #DictCursor : select 결과를 'dict type' 형태로 접근 가능 
    # 예 :{'code:1, 'sang':'mouse' ...} --> row['code'], row['sang'] 가능. 원래는  row[0] 이런식
```
> 📍 줄 위치: fpro10db/app.py `load_dotenv` 8~9행 / `secret_key` 12행 / DB 설정 `os.getenv` 15~19행 / `get_conn` 21~31행 / `DictCursor` 29행 / `autocommit=False` 30행

### 🔧 DB 설정과 연결 코드, 각각 무슨 역할?

| 코드 | 역할 |
|---|---|
| `os.getenv("DB_HOST", "127.0.0.1")` | **환경 변수**에서 값을 읽고, 없으면 두 번째 값(기본값)을 씀. 코드를 안 고치고 환경에 따라 접속 정보를 바꿀 수 있음 |
| `load_dotenv()` | `.env` 파일 안의 `KEY=값`을 환경 변수로 등록해 줌 (`pip install python-dotenv`) |
| `pymysql.connect(...)` | DB에 연결해서 **connection 객체**를 돌려줌 |
| `charset="utf8mb4"` | 한글·이모지까지 되는 문자 집합 (코드 주석에 `urf8mb4` 오타를 고친 흔적이 있음) |
| `cursorclass=DictCursor` | 결과를 튜플이 아니라 **dict**로 돌려줌 → `row["code"]`, 템플릿에서는 `row.code` |
| `autocommit=False` | 자동 저장을 끄고, 내가 `commit()`을 호출해야 DB에 반영됨 |
| `app.secret_key` | 여기서는 `flash` 메시지(세션을 씀)를 쓰려고 필요 (WEEK 10 세션과 같은 원리) |

### 목록·추가·삭제 흐름

> 📂 **fpro10db/app.py** — 원본 35~56행(목록), 63~97행(추가 처리), 144~158행(삭제) 순서대로

```python
@app.get("/")
def index():
    return redirect(url_for("show_list"))

@app.get("/show/")
def show_list():
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("select code, sang, su, dan from sangdata order by code asc")
            rows = cur.fetchall() #select 결과를 모두 가져오기

        messages = list(get_flashed_messages()) #저장된 메세지 읽기
        return render_template("list.html", rows=rows, messages=messages)

    except pymysql.err.IntegrityError as e:
        print(e)

    except Exception as e2:
        print(e2)
    finally:
        conn.close()

# ... (중간 생략)

@app.post("/add/")
def add_save(): #추가 처리
    sang = (request.form.get("sang") or "").strip()
    su_raw = (request.form.get("su") or "").strip() #"23"
    dan_raw = (request.form.get("dan") or "").strip()

    #서버에서도 클라이언트가 전달한 입력자료 검사
    if not sang or not su_raw or not dan_raw.isdigit():
        flash("sang은 필수, su, dan은 숫자만 허용")
        return redirect(url_for("add_form"))

    su = int(su_raw) #연산없이 추가할 경우라면 숫자화하지 않아도 된다.
    dan = int(dan_raw)

    #새상품 추가 처리
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            #code는 자동증가를 위해 프로그램으로 작성
            cur.execute("select max(code) as max_code from sangdata")
            row = cur.fetchone()
            max_code = row["max_code"] if row else None
            next_code =(max_code + 1) if max_code is not None else 1

            #추가 
            cur.execute("insert into sangdata(code, sang, su, dan) values(%s, %s, %s, %s)", (next_code, sang, su, dan))
            conn.commit() #커밋
            return redirect(url_for("show_list")) #추가 후 목록 보기 

    except Exception as e:
        conn.rollback() #실패시 롤백
        flash(f"저장 실패 : {e}")
        return redirect(url_for("add_form"))
    finally:
        conn.close()

# ... (중간 생략)

@app.post("/delete/<int:code>/")
def delete_row(code:int):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("delete from sangdata where code=%s", (code,))
            conn.commit() #커밋
            flash("삭제 성공")
            return redirect(url_for("show_list")) #삭제 후 목록 보기
    except Exception as e:
        conn.rollback() #실패시 롤백
        flash(f"삭제 실패 : {e}")
        return redirect(url_for("show_list"))
    finally:
        conn.close()
```
> 📍 줄 위치: fpro10db/app.py `index` 35~37행 / `show_list` 39~56행 / `add_save` 63~97행 / 서버 검사 70~72행 / `int(su_raw)` 74행 / `max(code)` 82행 / `insert` 88행 / `commit` 89행 / `rollback` 93행 / `delete_row` 144~158행

| 주소 | method | 하는 일 |
|---|---|---|
| `/` | GET | `/show/`로 `redirect` |
| `/show/` | GET | 목록 조회 → `list.html` |
| `/add/` | GET / POST | 추가 폼 보여 주기 / 입력 검사 후 `insert` |
| `/edit/<int:code>/` | GET / POST | 기존 값을 채운 수정 폼 / `update` |
| `/delete/<int:code>/` | **POST** | `delete` 후 목록으로 이동 |

추가·수정·삭제는 모두 같은 패턴이에요. **① 값 검사 → ② `try`에서 쿼리 실행 + `commit()` → ③ 실패하면 `rollback()` + `flash`로 안내 → ④ `finally`에서 `conn.close()`.** WEEK 05에서 배운 transaction(`commit` / `rollback`)이 그대로 웹 코드에 들어왔어요. 성공하면 `redirect`로 목록에 가는데, `flash("삭제 성공")`처럼 저장해 둔 메시지를 목록 화면이 `get_flashed_messages()`로 **한 번만** 꺼내 보여 줍니다.

### 입력 검사는 서버와 브라우저, 양쪽에서

> 📂 **fpro10db/static/validate_add.js** — 원본 7~33행 / **templates/list.html** — 원본 38~42행

```javascript
    form.addEventListener("submit", (e) => {
        //alert("ok");
        const sang = document.getElementById("sang").value.trim();
        const su = document.getElementById("su").value.trim();
        const dan = document.getElementById("dan").value.trim();

        // 1) 필수 입력 체크 
        if(sang ===""){
            alert("상품명을 입력하세요.");
            document.getElementById("sang").focus();
            e.preventDefault();
            return;
        }
        // 2) 수량, 단가 숫자 체크(정규표현식)
        if(!/^\d+$/.test(su)){ //정규표현식.test(검사할대상)
            alert("수량은 숫자만 입력하세요.");
            document.getElementById("su").focus();
            e.preventDefault();
            return;  
        }
        if(!/^\d+$/.test(dan)){
            alert("단가는 숫자만 입력하세요.");
            document.getElementById("dan").focus();
            e.preventDefault();
            return;  
        }
```
```html
<!-- list.html: 삭제는 링크가 아니라 POST form + 확인창 -->
<form action="{{url_for('delete_row', code=row.code)}}" method="post" style="display:inline;"
onsubmit="return confirm('정말 삭제하시겠습니까?');">
    <button type="submit">삭제</button>
</form>
```
> 📍 줄 위치: validate_add.js `submit` 7행 / 상품명 검사 14행 / 수량 정규식 21행 / 단가 정규식 27행, list.html 삭제 `form` 38~42행

브라우저 쪽 검사(`/^\d+$/.test(...)` — 처음부터 끝까지 숫자만)는 사용자에게 빨리 알려 주기 위한 것이고, **서버에서도 같은 검사**(`dan_raw.isdigit()`)를 한 번 더 하고 있었어요. WEEK 10에서 "검증이 브라우저에만 있다"고 했던 문제를 이 프로젝트에서는 풀어 둔 셈입니다. 삭제를 링크가 아니라 **POST 폼**으로 만든 점도 WEEK 10 장바구니와 달라진 부분이에요.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **서버 검사에 빠진 칸이 있다.** 70행은 `not sang or not su_raw or not dan_raw.isdigit()`인데, **`su_raw`(수량)는 비었는지만 보고 숫자인지는 안 봐요.** 그런데 74행에서 `int(su_raw)`를 `try` **밖에서** 실행해서, 수량에 `abc`나 `1.5`를 서버로 직접 보내면 `ValueError`로 **500 오류**가 났습니다 (추가와 수정 모두). 반대로 `-5`는 `int("-5")`가 되어 **그대로 저장**됐어요(브라우저의 정규식은 막지만 서버는 못 막음). `dan_raw.isdigit()`처럼 `su_raw.isdigit()`도 확인하면 해결돼요.
- **수정 화면에는 브라우저 검사가 없다.** `form_edit.html`에는 `<script>`가 없어서(`form_add.html`은 27행에서 `validate_add.js`를 불러요) 수정에서는 틀린 값을 넣으면 **서버까지 갔다가** 안내가 돌아옵니다.
- **목록 조회가 실패하면 아무것도 돌려주지 않는다.** `show_list`의 `except` 두 개(50~54행)는 `print`만 하고 `return`이 없어서, 쿼리 오류가 나면 함수가 `None`을 돌려줘요. 테이블이 없는 상황을 만들어 실행했더니 `TypeError: The view function ... did not return a valid response`로 500 오류가 났습니다. DB 서버가 꺼져 있을 때도 500이었는데, 이건 `get_conn()`이 `try` 밖(41행)에 있기 때문이에요. 안내 문구를 `flash`하고 `redirect`하거나, 오류 화면을 돌려줘야 합니다.
- **읽다가 든 생각 (실행으로 확인은 못 했어요).** 82~88행은 `max(code) + 1`로 새 코드를 만드는데, 두 사람이 **동시에** 추가하면 같은 번호를 읽을 수 있을 것 같아요. 그럴 때는 DB의 `AUTO_INCREMENT`를 쓰는 게 안전합니다. 방명록(02)의 `id`는 코드 주석처럼 `AUTO_INCREMENT`에 맡기고 있었어요.

**🐸 느낀 점**: "검사 → 실행 → `commit` → 실패하면 `rollback` → `finally`로 닫기"를 추가·수정·삭제에서 계속 반복하다 보니 패턴이 몸에 붙었어요. 그런데 이 패턴을 지켜도 **검사에서 하나 빠지면(`su_raw`) 500 오류로 새어 나온다**는 걸 보고, 검사 대상을 하나씩 짚어 가며 확인하는 습관이 필요하다고 느꼈습니다.

---

## 02. 방명록 — 검색(LIKE)과 자동 escape

두 번째 프로젝트는 **방명록(`guestbook`)** 이에요. 구조는 01과 비슷하고, **이름·내용 검색**이 새로 생겼습니다.

> 📂 **fpro11guestbook/app.py** — 원본 31~61행(목록 + 검색), 69~89행(추가) 순서대로

```python
@app.get("/main")
def show_main():
    q = (request.args.get("q") or "").strip()

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            if q:
                like = f"%{q}%"
                # SQL의 LIKE 검색을 “부분 포함 검색”으로 만들기 위해 사용한 문자열이다.
                # q가 사용자가 검색창에 입력한 단어(예: "길동")라면 "%" + q + "%" 와 같고 결과는 "%길동%" 이 됨. 
                # 예시 매칭 : "홍길동", "길동입니다", "홍길동님 반가워요" ...
                cur.execute(
                    """
                    SELECT id, name, message, created_at FROM guestbook
                    WHERE name LIKE %s OR message LIKE %s ORDER BY id DESC
                    """,
                    (like, like)
                )
            else:
                cur.execute(
                    """
                    SELECT id, name, message, created_at FROM guestbook
                    ORDER BY id DESC
                    """
                )
            rows = cur.fetchall()

        return render_template("main.html", rows=rows, q=q)
    finally:
        conn.close()

# ... (중간 생략)

@app.post("/add")
def add_save():
    name = (request.form.get("name") or "").strip()
    message = (request.form.get("message") or "").strip()

    if not name or not message:
        # flash("메세지")는 사용자에게 “한 번만 보여줄 알림 메시지”를 세션에 저장하는 코드
        flash("이름과 메시지는 필수입니다.")  # 메시지를 저장해두면 html에서 get_flashed_messages()로 읽음
        return redirect(url_for("add_form"))

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            # id는 MariaDB가 자동으로 1부터 넣어줌. AUTO_INCREMENT
            cur.execute(
                "INSERT INTO guestbook (name, message) VALUES (%s, %s)", (name, message)
            )
        conn.commit()
        return redirect(url_for("show_main"))
    finally:
        conn.close()
```
> 📍 줄 위치: fpro11guestbook/app.py `show_main` 31~61행 / 검색어 `q` 33행 / `LIKE` 문자열 39행 / 검색 쿼리 43~49행 / 전체 쿼리 51~55행 / 화면 렌더링 59행 / `add_save` 69~89행 / 필수 검사 74~77행 / `INSERT` 83~85행

> 📂 **fpro11guestbook/templates/main.html** — 원본 21~25행, 31~36행

```html
<form action="{{ url_for('show_main') }}" method="get">
    <input name="q" value="{{ q }}" placeholder="이름 또는 내용 검색">
    <button type="submit">검색</button>
    <a href="{{ url_for('show_main') }}">검색 초기화</a>
</form>

{% for r in rows %}
<tr>
<td>{{ r.id }}</td>
<td>{{ r.name }}</td>
<td>{{ r.message }}</td>
<td>{{ r.created_at }}</td>
```
> 📍 줄 위치: main.html 검색 `form` 21~25행 / `value="{{ q }}"` 22행 / `for` 31행 / `{{ r.message }}` 35행

| 코드 | 역할 |
|---|---|
| `like = f"%{q}%"` | 검색어 앞뒤에 `%`를 붙여 **"포함" 검색**이 되게 함 (`길동` → `%길동%`) |
| `WHERE name LIKE %s OR message LIKE %s` | 이름 **또는** 내용에 검색어가 있으면 조회 |
| `(like, like)` | `%s` 자리에 값을 **따로** 넘김(**parameter binding**) |
| `ORDER BY id DESC` | 최신 글이 위로 |
| `try: ... finally: conn.close()` | 어떤 경우에도 연결을 닫음 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **템플릿은 입력값을 자동으로 escape한다.** 이름에 `<b>굵게</b>`, 내용에 `<script>alert(1)</script>`를 넣어 글을 등록한 뒤 목록 페이지를 열었더니 `&lt;script&gt;` 로 바뀌어 **글자로 보였고**, 실제 `<script>` 태그는 없었어요. WEEK 10에서 `f"""..."""`로 직접 만든 HTML에는 태그가 그대로 들어갔던 것과 **정반대**입니다. 값을 보여 줄 때는 직접 문자열을 이어 붙이지 않고 `render_template`의 `{{ }}`를 쓰는 이유가 이거였어요.
- **`%`를 검색하면 전부 나온다.** 검색어 `%`를 넣으면 `like`가 `%%%`가 돼서 **글이 모두** 조회됐어요. parameter binding 덕분에 SQL 문장이 깨지는 건 아니지만(SQL injection은 막음), `%`와 `_`가 `LIKE`의 **특수문자**라는 건 사용자 입력에서도 그대로 작동합니다. 검색어 안의 `%`를 `\%`로 바꾸는 처리가 필요하다는 걸 알았어요.
- **없는 글을 수정하려고 하면 목록으로 돌아간다.** `/edit/999`를 열면 `flash("수정할 글을 찾을 수 없음.")`과 함께 `/main`으로 `redirect`됐어요. 01의 `show_list`와 달리 **오류가 아니라 안내**로 끝나서 좋았습니다.
- **들여쓰기에 탭이 섞여 있다.** `get_conn`의 18~20행과 검색 주석(41~42행)은 스페이스가 아니라 **탭**으로 들여쓴 줄이에요. 괄호 안이나 주석이라 실행에는 문제가 없었지만(그대로 실행됨), 에디터 설정에 따라 줄이 어긋나 보일 수 있어서 한 가지로 통일하는 게 좋아요. (이 글의 코드 블록에서는 탭을 스페이스 4칸으로 바꿔서 보여 줘요.)
- **DB 이름 기본값이 프로젝트마다 다르다.** `fpro10db`의 `DB_NAME` 기본값은 `test`, `fpro11guestbook`은 `mydb`예요. 환경 변수로 읽는 덕분에 코드를 안 고치고도 바꿀 수 있는 부분인데, 기본값만 믿고 실행하면 "테이블이 없다"는 오류를 만날 수 있어서 기억해 둘 것 같아요.

**🐸 느낀 점**: SQL을 직접 이어 붙이지 않고 `%s`에 값을 따로 넘기는 것과, 화면에 보여 줄 때 템플릿이 escape해 주는 것이 **둘 다 "입력을 믿지 않는" 장치**라는 걸 이번 프로젝트에서 한 번에 이해했어요. 한쪽은 DB로 가는 길, 다른 쪽은 브라우저로 가는 길을 지켜 주더라고요.

---

## 03. 로그인과 접근 제한 — 세션으로 "로그인한 사람만" 보여 주기

세 번째는 **직원 로그인**이에요. 직원번호와 이름이 `jikwon` 테이블과 맞으면 `session`에 저장하고, 로그인한 사람만 직원 목록과 **담당 고객 목록**을 볼 수 있어요. WEEK 06의 `jikwon`, `buser`, `gogek` 테이블이 다시 나왔습니다.

> 📂 **fpro12login/app.py** — 원본 37~70행(로그인 처리), 72~93행(담당 고객), 121~124행(로그아웃) 순서대로

```python
@app.post("/login")
def login_post():
    jikwonno_raw = (request.form.get("jikwonno") or "").strip()
    jikwonname = (request.form.get("jikwonname") or "").strip()

    if not jikwonno_raw.isdigit() or not jikwonname:
        flash("직원 번호는 숫자여야 합니다.")
        return redirect(url_for("login_form"))

    jikwonno = int(jikwonno_raw)

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""SELECT jikwonno,jikwonname FROM jikwon WHERE jikwonno = %s AND jikwonname = %s""", (jikwonno, jikwonname))
            me = cur.fetchone()
            if not me:
                flash("로그인 실패 !: 직원 번호와 이름이 일치하지 않습니다.")
                return redirect(url_for("login_form"))
            # 로그인 성공
            cur.execute("""SELECT jikwonno,jikwonname,busername,jikwonjik,jikwonpay,
                year(jikwonibsail) as jikwonibsail_year
                from jikwon inner join buser
                on busernum=buserno order by jikwonno""")
            rows = cur.fetchall()

        #세션 생성 : 직원번호와 이름이 일치하면 세션에 저장
        session["jikwonno"] = me["jikwonno"]
        session["jikwonname"] = me["jikwonname"]
        return render_template("jikwonlist.html", rows=rows, login_user=me)
            
            
    finally:
        conn.close()

# ... (중간 생략)

@app.get("/gogek/<int:jikwonno>")
def gogek_list(jikwonno:int):
    if "jikwonno" not in session:
        flash("로그인 후 이용 가능합니다.")
        return redirect(url_for("login_form"))

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            #gogekdamsano(담당직원번호)로 고객검색
            cur.execute("""SELECT gogekno,gogekname,gogektel
                from gogek where gogekdamsano=%s order by gogekno""", (jikwonno,))
            rows = cur.fetchall()

            #직원 이름도 같이 표시하기
            cur.execute("SELECT jikwonname from jikwon where jikwonno=%s", (jikwonno,))
            emp = cur.fetchone()

        return render_template("gogek_list.html", rows=rows, empno=jikwonno, empname=(emp["jikwonname"] if emp else ""))
                
    finally:
        conn.close()

# ... (중간 생략)

@app.post("/logout")
def log_out():
    session.clear()
    return redirect(url_for("login_form"))
```
> 📍 줄 위치: fpro12login/app.py `login_post` 37~70행 / 입력 검사 42~44행 / 일치 확인 `SELECT` 51행 / 실패 처리 54~55행 / 직원 목록 `SELECT` 57~61행 / `session` 저장 64~65행 / 화면 렌더링 66행 / `gogek_list` 72~93행 / 로그인 확인 74~76행 / `log_out` 121~124행 / `session.clear()` 123행

> 📂 **fpro12login/templates/gogek_list.html** — 원본 19~29행

```html
        {% for r in rows %}
        <tr>
            <td>{{r.gogekno}}</td>
            <td>{{r.gogekname}}</td>
            <td>{{r.gogektel}}</td>
        </tr>
        {% else %} <!-- jinja2는 for문에 else 가능 -->
        <tr>
            <td colspan="3">담당 고객이 없습니다.</td>
        </tr>
        {% endfor %}
```
> 📍 줄 위치: gogek_list.html `for` 19행 / `else` 25행 / `endfor` 29행

| 코드 | 역할 |
|---|---|
| `if "jikwonno" not in session:` | 세션에 로그인 정보가 없으면 **들어오지 못하게** 하는 입구 검사 (`/jikwon`, `/gogek/<int:jikwonno>` 둘 다) |
| `session["jikwonno"] = me["jikwonno"]` | 로그인에 성공한 사람의 번호·이름을 세션에 저장 |
| `session.clear()` | 로그아웃 — 세션 내용을 모두 지움 |
| `{% for ... %}{% else %}` | Jinja2의 `for`는 **반복할 게 하나도 없을 때** `else`가 실행돼서 "담당 고객이 없습니다" 표시 |
| `where jikwonno = %s and jikwonname = %s` | 번호와 이름이 **둘 다** 맞아야 로그인 |

파일 맨 끝의 주석에는 "로그인 후 고객 목록 주소를 복사해서 다른 창에 붙여 넣으면 세션이 남아 있어 바로 보이고, 로그아웃 후에는 로그인 창으로 간다"고 직접 확인한 내용이 적혀 있었어요. 저도 같은 순서로 실행해 보니 로그인 전에는 `/jikwon`과 `/gogek/2` 모두 **302로 `/login`에 보내졌고**, 로그아웃 뒤에 `/gogek/2`를 다시 열어도 마찬가지였습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **로그인했으면 남의 고객 목록도 볼 수 있다.** 74~76행은 "로그인했는가"만 확인하고 **"그 번호가 내 번호인가"는 확인하지 않아요.** 직원 1번으로 로그인한 상태에서 주소를 `/gogek/2`로 바꿨더니 **2번 직원의 고객 목록이 그대로** 나왔습니다. 주소 속 번호만 바꾸면 다른 사람 자료가 보이는 이런 문제를 **IDOR**(Insecure Direct Object Reference, 안전하지 않은 직접 객체 참조)라고 부른다고 해요. 고치려면 `jikwonno != session["jikwonno"]`일 때 막으면 됩니다. (직원 전체 목록의 링크를 누르면 누구 고객이든 볼 수 있게 한 설계라면, 그 의도를 주석으로 적어 두는 게 좋겠어요.)
- **비밀번호가 없다.** 로그인이 "직원번호 + 이름"만으로 이루어져요. 둘 다 남이 알아내기 쉬운 값이라서, 연습 예제로는 괜찮지만 실제 서비스에서는 비밀번호(그것도 해시로 저장한 것)가 필요합니다.
- **로그인 성공 때 `redirect`가 아니라 바로 `render_template`을 돌려준다.** 66행 때문에 로그인 직후 응답이 **302가 아니라 200**이에요. 그래서 로그인 직후에 새로고침하면 **같은 POST가 다시 전송**돼요(브라우저가 양식 재전송을 확인하는 상황). `session`에 저장한 뒤 `redirect(url_for("jikwon_list"))`로 보내면 `/jikwon` 페이지가 따로 있으니 자연스러워요.
- **SQL injection 시도는 막혔다.** 이름 칸에 `' OR '1'='1`을 넣어 봤더니 로그인 실패로 `/login`에 돌아왔어요. `%s`에 값을 따로 넘기는 방식(51행) 덕분에 입력이 SQL이 아니라 **그냥 글자**로 처리됐습니다.
- **같은 `SELECT`가 두 곳에 있다.** 직원 전체 목록을 읽는 쿼리가 57~61행(로그인 직후)과 104~108행(`/jikwon`)에 똑같이 들어 있어요. 함수 하나로 빼면 고칠 때 한 곳만 고치면 됩니다.

**🐸 느낀 점**: `if "jikwonno" not in session` 한 줄이 "로그인 여부"를 지켜 주는 걸 보고 신기했는데, 곧바로 **"로그인했다"와 "이 자료를 볼 권한이 있다"는 다르다**는 걸 직접 주소를 바꿔 보면서 알게 됐어요. 문 앞에서 신분증을 확인해도 방마다 열쇠가 따로 있어야 하는 것과 같았습니다.

---

## 04. REST API와 Ajax — 서버는 JSON만, 화면은 JavaScript가

지금까지는 서버가 **HTML 전체**를 만들어서 보냈어요. 이제는 서버가 **JSON 데이터만** 돌려주고, 화면은 브라우저의 JavaScript(WEEK 09.5의 `fetch`)가 그리는 구조를 배웠습니다. 이런 주소(URL)를 **API**라고 부르고, 주소와 method로 "무엇을 할지"를 표현하면 **REST** 방식이에요.

### 첫 REST API — GET으로 조회

> 📂 **fpro13rest/app.py** — 원본 9~30행 / **static/js/app.js** — 원본 8~42행

```python
@app.get("/api/friend")
def api_friendFunc():
    name = request.args.get("name","").strip()
    age_str = request.args.get("age","").strip()
    #입력 검증
    if not name:
        return jsonify({"ok":False,"error":"name is required"}), 400 # 400: bad request 

    if not age_str.isdigit():
        return jsonify({"ok":False,"error":"age is required"}), 400

    age= int(age_str)
    age_group = f"{(age // 10 )* 10}대" # 23->20대

    return jsonify({
        "ok":True,
        "name":name,
        "age":age,
        "age_group":age_group,
        "message":f"{name}님은 {age}살 {age_group}입니다"
    })
```
```javascript
$("#sendBtn").addEventListener("click", async () => { //비동기 처리
    const name = $("#name").value.trim();
    //console.log("name", name);
    const age = $("#age").value.trim();  // console.age -> const age 로 수정 (변수 선언 안 돼서 window.age(input 엘리먼트)를 잘못 참조하던 버그)

    const params = new URLSearchParams({name, age}); // 공백,한글이 포함된 경우 자동 인코딩
    const url = `/api/friend?${params.toString()}`;
    //console.log(url);

    $("#result").textContent = "요청 중 ..." //서버에 자료요청 시간이 길어지면 보이는 메세지 

    try{
        const res = await fetch(url, {
            method:"GET",
            headers:{"Accept":"application/json"}
        });

        const data = await res.json(); // 응답 본문을 json으로 파싱해서 js 객체화 

        if(!res.ok || data.ok === false){
            $("#result").innerHTML = `<span class ="error">에러 : ${data.error}</span>`;
            return;   // 추가: 에러일 때 아래 성공 처리 코드가 덮어쓰지 않도록 여기서 종료
        }

        //요청 성공인 경우
        $("#result").innerHTML = `
            <div>이름 : ${data.name}</div>
            <div>나이 : ${data.age}</div>
            <div>연령대 : ${data.age_group}</div>
            <div>메세지 : ${data.message}</div>
        `;
    }catch(err){
        $("#result").innerHTML = `<span class ="error">네트워크 파싱 오류 : ${err}</span>`;
    }
})
```
> 📍 줄 위치: fpro13rest/app.py `api_friendFunc` 9~30행 / 이름 검사 14~15행 / 나이 검사 17~18행 / `400` 15행·18행 / `age_group` 21행 / 성공 `jsonify` 23~29행, app.js `click` 8행 / `URLSearchParams` 13행 / `fetch` 20~23행 / `res.json()` 25행 / 오류 처리 27~30행 / 성공 출력 33~38행 / `catch` 39~41행

| 코드 | 역할 |
|---|---|
| `request.args.get("name", "")` | Query String에서 값을 꺼냄 (없으면 빈 문자열) |
| `jsonify({...})` | dict를 **JSON 응답**으로 바꿔 돌려줌 (`Content-Type: application/json`) |
| `, 400` | 두 번째 값은 **HTTP 상태 코드.** 400은 "요청이 잘못됐다"(bad request) |
| `new URLSearchParams({name, age})` | 주소 뒤에 붙일 Query String을 **자동으로 인코딩**해서 만듦 (한글, 공백도 안전) |
| `!res.ok \|\| data.ok === false` | HTTP 상태가 오류이거나, 서버가 `ok: false`로 알려 준 경우 |

### 같은 API를 `fetch`와 `axios`로 — 상품 table

다음 프로젝트는 상품 JSON을 **`fetch`로 읽는 화면(`/fetch`)** 과 **`axios`로 읽는 화면(`/axios`)** 을 나란히 만든 거예요. WEEK 09.5에서 배운 비교를 서버 쪽까지 붙여서 해 본 셈입니다.

> 📂 **fpro14rest_ajax/app.py** — 원본 10~46행 (DB 비밀번호는 글에서 바꿔 적음)

```python
@app.get("/legacy")
def legacy_f():
    pass    # 생략

@app.get("/async")
def async_f():
    pass    # 생략

@app.get("/fetch")
def fetch_f():
    return render_template("show3.html")

@app.get("/axios")
def axios_f():
    return render_template("show4.html")

@app.get("/api/sangdata")
def sangdata():
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="비밀번호",
        database="test",
        charset="utf8",
        port=3305
    )

    cur = conn.cursor()
    cur.execute("select code,sang,su,dan from sangdata")
    columns = [col[0] for col in cur.description]
    rows = cur.fetchall()
    result = [dict(zip(columns, row)) for row in rows]
    print(result)
    cur.close()
    conn.close()

    return jsonify(result)
```
> 📍 줄 위치: fpro14rest_ajax/app.py `/legacy` 10~12행 / `/async` 14~16행 / `/fetch` 18~20행 / `/axios` 22~24행 / `/api/sangdata` 26~46행 / `cur.description` 39행 / `jsonify(result)` 46행

> 📂 **fpro14rest_ajax/templates/show3.html** — 원본 13~50행 (`fetch`) / **show4.html** — 원본 17~51행 (`axios`) 중 차이가 나는 부분만

```javascript
    <script>
        document.getElementById("loadBtn").addEventListener("click", function(){
            fetch("/api/sangdata")
            .then(response => {
                if(!response.ok){
                    throw new Error("서버 오류");
                }
                return response.json();
            })
            .then(data => {
                const table = document.getElementById("resultTable");
                table.innerHTML = "";
                
                if(data.length === 0){
                    table.innerHTML = "<tr><td>자료 없음</td></tr>";
                    return;
                }
                
                let headerRow = "<tr>";
                    // mysql이 넘어옴 
                    Object.keys(data[0]).forEach(key => {
                        headerRow += `<th>${key}</th>`;
                    })

                headerRow += "</tr>";
                table.innerHTML = headerRow;

                //자료 채우기 
                data.forEach(row =>{
                    let rowHtml = "<tr>";
                    Object.values(row).forEach(value =>{
                        rowHtml += `<td>${value}</td>`;
                    })
                    rowHtml += "<tr>";
                    table.innerHTML += rowHtml;
                })
            })
        })
```
```javascript
// show4.html (axios) - fetch와 다른 부분
try {
    const response = await axios.get("/api/sangdata");
    const data = response.data;
    // ... 아래 table 만드는 코드는 show3와 같음
} catch (error) {
    alert("에러 : " + error);
}
```
> 📍 줄 위치: show3.html `fetch` 15행 / `response.ok` 17행 / `response.json()` 20행 / 헤더 만들기 31~38행 / 행 만들기 41~48행 / `rowHtml += "<tr>"` 46행, show4.html `axios.get` 18행 / `response.data` 19행 / `catch` 48~50행 / `rowHtml += "<tr>"` 44행

| | `fetch` (show3) | `axios` (show4) |
|---|---|---|
| 응답에서 데이터 꺼내기 | `response.json()` (한 번 더 `then`) | `response.data` (이미 JSON 객체) |
| 서버 오류(500 등) | 응답이 와도 **오류로 안 침** → `response.ok`를 직접 확인해서 `throw` | **자동으로 예외**(`AxiosError`) |
| 오류를 잡는 곳 | `.catch()`가 필요 | `try / catch` |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`<tr>`을 닫지 않아서 빈 줄이 생긴다.** show3의 46행(show4는 44행) `rowHtml += "<tr>";`은 `</tr>`이어야 해요. `<tr>` 개수를 세어 보니 (제 테스트 데이터 상품 3개 기준) **7개**였어요(헤더 1 + 상품 3 + **빈 줄 3**). 브라우저가 `<tr>`을 자동으로 닫아 줘서 화면은 멀쩡해 보이지만 DOM에는 **빈 행이 상품 수만큼** 끼어 있었습니다. `fetch`, `axios` 두 화면 모두 똑같았어요.
- **열 순서가 SQL과 다르다.** SQL은 `select code,sang,su,dan`인데 table 머리글은 **`code dan sang su`** 순서로 나왔어요. Flask의 `jsonify`가 JSON 키를 **알파벳 순으로 정렬**해서 보내기 때문이에요. `Object.keys(data[0])`로 머리글을 만들면 이 정렬된 순서가 그대로 나옵니다. 순서가 중요하면 머리글 배열을 직접 적어 두는 방법이 있어요.
- **`fetch` 쪽은 서버 오류가 화면에 안 보인다.** DB를 끄고 API가 500을 돌려주게 해서 두 화면을 눌러 봤더니, `axios`는 `에러 : AxiosError: Request failed with status code 500` 경고창이 떴는데 **`fetch`는 아무 표시도 없이** 콘솔에만 `Uncaught (in promise)`가 남았어요. show3에는 `.catch()`가 없기 때문입니다. (`response.ok`가 아니면 `throw new Error("서버 오류")`까지는 했는데, 던진 예외를 잡는 곳이 없었어요.)
- **`/legacy`와 `/async`는 눌러도 500이다.** 10~16행이 `pass`(생략)라서 함수가 `None`을 돌려주고, 누르면 `TypeError ... did not return a valid response`로 500 오류가 나요. 메뉴에는 링크가 있지만(main.html) 아직 안 만든 화면이라, `return "준비 중"`이라도 적어 두면 좋겠어요.
- **오류 안내에서 "required"가 거짓말을 한다.** `/api/friend?age=abc`나 `age=-5`처럼 **필수는 채웠는데 숫자가 아닌** 경우에도 `age is required`가 돌아와요(18행). 브라우저의 `<input type="number">`가 글자를 못 넣게 막아 줘서 화면에서는 안 보이지만, 직접 API를 부르면 보여요. `age must be a non-negative integer`처럼 **무엇이 잘못됐는지** 알려 주면 더 좋습니다.
- **받은 값을 `innerHTML`에 그대로 넣는다.** app.js 33~38행은 서버가 준 이름 등을 템플릿 문자열로 `innerHTML`에 넣어요. 이름에 `<img ...>`를 넣어 요청했더니 결과 영역에 **`<img>` 요소가 실제로 만들어졌어요**(이름·메시지 두 곳). 01~02의 "입력은 믿지 않는다"가 JavaScript 쪽에도 똑같이 적용됩니다. 글자만 넣을 거면 `textContent`를 쓰면 안전해요.
- **고친 흔적이 코드에 남아 있다.** app.js 11행 주석처럼 `console.age`를 `const age`로 고친 이야기를 직접 적어 두셨어요. 오류의 이유(변수 선언이 안 돼서 `window.age`라는 입력창 요소를 잘못 참조)까지 적혀 있어서 복습에 좋았습니다.

**🐸 느낀 점**: `fetch`와 `axios`의 차이를 글로만 보면 "문법이 다르다" 정도였는데, **서버가 오류를 돌려줬을 때 화면에 보이느냐 안 보이느냐**로 직접 확인하니 훨씬 선명했어요. 그리고 `<tr>` 하나가 `</tr>`가 아니었던 건 화면이 멀쩡해서 지나치기 딱 좋은 실수였습니다.

---

## 05. REST로 만든 CRUD와 조회 API — URL은 "무엇을", method는 "어떻게"

이제 상품 **추가·수정·삭제**까지 REST 방식으로 만들었어요. 주소는 **상품이라는 "대상"** 을 가리키고, **GET·POST·PUT·DELETE라는 method가 "행동"** 을 나타냅니다. 파일 안에 이런 설계가 주석으로 적혀 있었어요.

| method | 주소 | 하는 일 | 코드의 함수 |
|---|---|---|---|
| GET | `/api/sangdata` | 전체 조회 | `list_sangdata` |
| GET | `/api/sangdata/1` | 1번 상품 조회 | **(주석에만 있고 코드에는 없음)** |
| POST | `/api/sangdata` | 상품 추가 | `create_sangdata` |
| PUT | `/api/sangdata/1` | 1번 상품 수정 | `update_sangdata` |
| DELETE | `/api/sangdata/1` | 1번 상품 삭제 | `delete_sangdata` |

> 📂 **fpro15rest_crud/app.py** — 원본 21~76행 / **db.py** — 원본 전체

```python
@app.get("/api/sangdata")
def list_sangdata():
    sql = "select code,sang,su,dan from sangdata order by code asc"

    with get_connFunc() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()

    return jsonify({"ok":True, "datas":rows})
# 새 상품 추가 
@app.post("/api/sangdata")
def create_sangdata():
    data = request.get_json()
    #print("data:", data)

    code = data["code"]
    sang = data["sang"]
    su = int(data["su"]) #수량이 연산에 참여하지 않는다면 굳이 int X 
    dan = int(data["dan"])
    isql = "insert into sangdata(code,sang,su,dan) values(%s,%s,%s,%s)"

    with get_connFunc() as conn:
        with conn.cursor() as cur:
            cur.execute(isql,(code,sang,su,dan))
    return jsonify({"ok":True})

# 상품 수정 
@app.put("/api/sangdata/<int:code>")
def update_sangdata(code):
    data = request.get_json()

    sang = data["sang"]
    su = data["su"]
    dan = data["dan"]
    usql ="update sangdata set sang=%s,su=%s,dan=%s where code=%s"

    with get_connFunc() as conn:
        with conn.cursor() as cur:
            cur.execute(usql,(sang,su,dan,code))
    return jsonify({"ok":True})

# 상품 삭제
@app.delete("/api/sangdata/<int:code>")
def delete_sangdata(code):
    try:
        dsql ="delete from sangdata where code=%s"

        with get_connFunc() as conn:
            with conn.cursor() as cur:
                cur.execute(dsql,(code,))
                if cur.rowcount == 0:
                    return jsonify({"ok":False, "msg":"해당 자료 없음"})
        return jsonify({"ok":True, "msg":"삭제 완료"})
    except Exception as err:
        return jsonify({"ok":False, "msg":str(err)})
```
```python
import pymysql
import os

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3305"))
DB_USER = os.getenv("DB_HOST", "root")
DB_PASSWORD = os.getenv("DB_HOST", "***")
DB_NAME = os.getenv("DB_HOST", "test")

def get_connFunc():
    return pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )
```
> 📍 줄 위치: fpro15rest_crud/app.py `list_sangdata` 21~30행 / `create_sangdata` 32~46행 / `get_json()` 34행 / `update_sangdata` 49~61행 / `delete_sangdata` 64~76행 / `rowcount` 72행, db.py `DB_HOST`~`DB_NAME` 4~8행 / `get_connFunc` 10~20행 / `autocommit=True` 19행

> 📂 **fpro15rest_crud/static/js/myapp.js** — 원본 29~77행(조회 + 추가), 109~130행(삭제)

```javascript
// 전체 자료 읽기   - 시작시, 추가후 실행
async function loadAll() {
    const res = await fetch("/api/sangdata", {
        method:"GET"       // 전체 자료 조회
    });
    const result_datas = await res.json();
    // console.log(datas);
    // alert(datas);

    tbody.innerHTML = "";

    result_datas.datas.forEach(r => {
        const tr = document.createElement("tr");

        tr.innerHTML = "<td>" + r.code + "</td>" +
            "<td>" + r.sang + "</td>" +
            "<td>" + r.su + "</td>" +
            "<td>" + r.dan + "</td>";
            
        tbody.appendChild(tr);
    });

    clearForm();
    setMsg("조회 완료");
}

// 상품 추가
async function addData() {
    // alert("add");
    const add_data = {
        code:code.value,
        sang:sang.value,
        su:Number(su.value),
        dan:Number(dan.value)
    } 
    // alert(add_data);
    // alert(JSON.stringify(add_data)) // JS객체를 JSON문자열로 변환 
    const res = await fetch("/api/sangdata", {
        method:"POST",  // 자료 추가
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify(add_data)       // JS객체를 JSON문자열로 변환해 서버로 전송
    })

    await res.json();
    setMsg("추가 완료")
    clearForm();

    loadAll();  // 추가 후 전체 자료 보기
}

// ... (중간 생략)

// 상품 삭제    
async function deleteData() {

    if(!code.value.trim()){
        alert("삭제할 상품 코드를 입력하세요");
        code.focus();
        return;
    }

    const res = await fetch("/api/sangdata/" + code.value, {
        method:"DELETE",  // 자료 삭제        
    });
    const imsi = await res.json();
    if(imsi.ok)
        setMsg(imsi.msg);
    else
        setMsg("삭제 오류 :" + imsi.msg);

    clearForm();

    loadAll();  // 삭제 후 전체 자료 보기
}
```
> 📍 줄 위치: myapp.js `loadAll` 30~53행 / `result_datas.datas` 40행 / `addData` 56~77행 / `JSON.stringify` 69행 / `deleteData` 110~130행 / `window.onload` 135행

### 🔧 REST API의 핵심 코드, 각각 무슨 역할?

| 코드 | 역할 |
|---|---|
| `@app.get / post / put / delete` | method마다 다른 함수를 연결. 같은 주소(`/api/sangdata`)도 method가 다르면 다른 일을 함 |
| `request.get_json()` | 요청 **본문(body)의 JSON**을 dict로 읽음 (프론트의 `JSON.stringify`와 짝) |
| `<int:code>` | 주소 속 값을 **정수로** 받음 (정수가 아니면 404) |
| `headers: {"Content-Type": "application/json"}` | "본문이 JSON이야"라고 서버에 알려 줌. 이게 없으면 `get_json()`이 거부(415) |
| `cur.rowcount` | 쿼리가 **영향을 준 행 수.** 삭제에서 0이면 "해당 자료 없음" |
| `autocommit=True` | 쿼리를 실행하면 바로 DB에 저장 (01의 `commit()` 호출이 필요 없음) |
| `db.py`를 따로 둠 | 접속 정보와 `get_connFunc()`를 한 파일에 모아서 `app.py`는 `from db import get_connFunc`만 함 |

### 직원·부서 조회 API (fpro16)

마지막 REST 프로젝트는 `jikwon` / `buser` 테이블을 **조회만** 하는 API 4개(직원 전체, 직원 1명, 부서 전체, 특정 부서의 직원)였어요.

> 📂 **fpro16rest_select/app.py** — 원본 31~48행(직원 1명), 66~81행(부서별 직원) / **static/js/app.js** — 원본 23~49행(table 그리기), 59~69행

```python
@app.get("/acorn/jikwon/<int:no>")
def jikwon_one(no):  # mariadb command로 확인
    # sql 변수는 함수 안에서 정의됨
    sql = """
        select jikwonno, jikwonname, busername, jikwonjik, jikwonpay,
        year(jikwonibsail) as ibsayear
        from jikwon
        inner join buser on jikwon.busernum = buser.buserno
        where jikwonno =%s
    """

    # 아래 with문들도 반드시 함수 안쪽(4칸 들여쓰기)에 있어야 sql을 쓸 수 있음
    with get_connFunc() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (no,))
            row = cur.fetchone()

    return jsonify({"ok": True, "data": row})

# ... (중간 생략)

# 특정 부서 직원 조회
@app.get("/acorn/buserpart/<int:no>")
def BuserPart(no):  # mariadb command로 확인
    # sql 변수는 함수 안에서 정의됨
    sql = """
        select jikwonno,jikwonname,jikwonjik,jikwonpay,
        year(jikwonibsail) as ibsayear from jikwon where busernum =%s
    """

    # 아래 with문들도 반드시 함수 안쪽(4칸 들여쓰기)에 있어야 sql을 쓸 수 있음
    with get_connFunc() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (no,))
            rows = cur.fetchall()

    return jsonify({"ok": True, "data": rows})
```
```javascript
function makeTable(rows){
    clearTable();
    
    if(!rows || rows.length ===0){
        setMsg("자료 없음");
        return;
    }

    let header = "<tr>";
    Object.keys(rows[0]).forEach(key => {
        header += "<th>" + key + "</th>";
    });

    header += "</tr>";
    thead.innerHTML = header;

    rows.forEach(r => {
        let tr = "<tr>";
        Object.values(r).forEach(v => {
        tr += "<td>" + v + "</td>";
        
    });
        tr += "</tr>";
        tbody.innerHTML += tr;
    });

}

// ... (중간 생략)

async function loadOne(){
    const no = jikwonno.value;
    const res = await fetch("/acorn/jikwon/" + no);  
    //const res = await fetch("/acorn/jikwon/" + no{
    //  mathod:"GET"
    //});
    const mydataOne = await res.json();
    makeTable([mydataOne.data]);

    setMsg("직원 1명 조회 완료");
}
```
> 📍 줄 위치: fpro16rest_select/app.py `jikwon_one` 31~48행 / `<int:no>` 31행 / `fetchone` 46행 / `BuserPart` 67~81행 / 조회 `jsonify` 48행·81행, app.js `makeTable` 23~49행 / `"자료 없음"` 27행 / `Object.keys(rows[0])` 32행 / `loadOne` 59~69행 / `makeTable([mydataOne.data])` 66행

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`db.py`의 환경 변수 이름이 전부 `DB_HOST`다.** fpro15와 fpro16의 `db.py` 6~8행이 `DB_USER = os.getenv("DB_HOST", ...)`, `DB_PASSWORD = os.getenv("DB_HOST", ...)`, `DB_NAME = os.getenv("DB_HOST", ...)`예요. 환경 변수 `DB_HOST=db.example`만 설정해서 읽어 봤더니 **사용자·비밀번호·DB 이름이 모두 `db.example`** 이 됐고, `DB_USER`, `DB_PASSWORD`, `DB_NAME`을 따로 설정해도 **무시**됐어요. 환경 변수를 안 쓰고 기본값으로만 돌릴 때는 티가 안 나서 지나치기 쉬웠어요. 같은 읽기를 `DB_USER`, `DB_PASSWORD`, `DB_NAME`으로 제대로 한 `fpro10db`~`fpro12login`의 코드와 비교하다가 알았습니다.
- **주석에는 있는데 코드에 없는 API.** 설계 주석(`GET /api/sangdata/1`)과 달리 **1개 조회 함수는 만들어져 있지 않았어요.** 처음 계획과 구현이 어긋난 곳이라 표에 따로 표시했어요.
- **없는 상품을 수정해도 "수정 완료"다.** `PUT /api/sangdata/777`처럼 없는 코드로 요청해도 서버는 `{"ok": true}`를 돌려주고, 화면에는 **수정 완료**가 떴어요. 삭제는 `rowcount`를 확인해서 `해당 자료 없음`을 돌려주는데, 수정에는 그 확인이 없습니다.
- **중복된 코드를 추가하면 화면이 조용히 멈춘다.** 이미 있는 코드로 추가하면 서버는 DB 오류로 **500(HTML 오류 페이지)** 을 돌려줘요. 그런데 `addData`의 `await res.json()`(72행)이 HTML을 JSON으로 읽으려다 `Unexpected token '<'` 오류로 **중단**돼서, "추가 완료" 안내도 입력칸 비우기도 실행되지 않았습니다(입력한 코드가 그대로 남아 있었어요). `res.ok`를 확인하고 `try / catch`로 안내해야 합니다.
- **필수 항목이 빠져도 500.** POST에서 `code` 같은 필수 항목이 빠진 JSON을 보내면 `data["code"]`에서 `KeyError`로 **500**이 났고, JSON 헤더 없이 보내면 **415**였어요. 서버에서 `data.get(...)`로 읽고 빠진 항목은 **400**으로 알려 주는 게 REST다운 응답이에요 (fpro13의 400 처리처럼).
- **없는 직원을 조회하면 화면이 멈춘다 (fpro16).** `/acorn/jikwon/999`는 `{"ok": true, "data": null}`을 돌려주고, `loadOne`은 `makeTable([null])`을 호출해서 `Object.keys(null)`에서 `TypeError: Cannot convert undefined or null to object`가 났어요. 그 바람에 안내 문구는 **직전 동작의 "전체 직원 조회 완료"** 가 그대로 남았습니다. `data`가 `null`이면 "해당 직원 없음"을 보여 주면 돼요.
- **"자료 없음"이 곧바로 덮어써진다.** 존재하지 않는 부서(`999`)의 직원을 조회하면 `makeTable`이 `setMsg("자료 없음")`을 하고 `return`하는데, 바로 뒤에서 `loadBuserPart`가 `setMsg("특정 부서 직원 조회 완료")`를 실행해서 **화면에는 "조회 완료"** 가 보였어요. 결과가 있는지 없는지를 알려 주는 한 줄이 무의미해진 셈입니다.
- **숫자가 아닌 직원 번호는 JSON이 아닌 HTML이 돌아온다.** `<int:no>`라서 `/acorn/jikwon/abc`는 Flask가 **404 HTML 페이지**를 돌려줘요(`content-type: text/html`). API라면 오류도 JSON으로 돌려주는 게 일관돼요.

**🐸 느낀 점**: URL에 동사를 쓰지 않고 `/api/sangdata` 하나에 method만 바꿔서 조회·추가·수정·삭제를 하는 게 처음엔 어색했는데, 표로 정리해 놓고 보니 **주소 하나에 일이 4개 붙는 구조**라 오히려 외우기 쉬웠어요. 그리고 `db.py`의 환경 변수 이름이 전부 `DB_HOST`인 건 "기본값으로 돌아가서 아무 증상이 없다"는 점이 제일 무서웠습니다. 증상이 없는 오타는 실행해서는 못 찾더라고요.

---

## 06. pandas로 통계 내기, 그리고 차트 — 데이터가 "보고서"가 되는 곳

마지막은 DB에서 읽은 데이터를 **`pandas`로 통계**를 내서 table로, 그리고 차트로 보여 주는 3가지였어요.

### 직원 자료와 직급별 통계 (fprodb)

> 📂 **fprodb/app.py** — 원본 15~25행, 31~98행 (`import`와 설명 주석 생략, DB 비밀번호는 글에서 바꿔 적음)

```python
config = {
    'host':'127.0.0.1',
    'user':'root',
    'password':'비밀번호',
    'database':'test',
    'port':3305,
    'charset':'utf8'   
}

def get_connection():
    return pymysql.connect(**config)

# ... (중간 생략)

@app.route("/dbshow", methods=['GET','POST'])
def dbshow():
    #부서명을 입력 받아 해당 부서에 근무 직원 출력 
    dept = request.args.get("dept","").strip()
    sql="""
        select j.jikwonno as 직원번호, j.jikwonname as 직원명, 
        b.busername as 부서명, b.busertel as 부서전화,
        j.jikwonpay as 연봉, j.jikwonjik as 직급
        from jikwon j inner join buser b
        on j.busernum = b.buserno
    """
    params =[]
    if dept:
        sql += " where b.busername like %s"
        params.append(f"{dept}%")

    sql += " order by j.jikwonno asc"

    #SQL 실행 
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
            cols =[c[0] for c in cur.description] #description :칼럼 등 여러정보 반환

    df =pd.DataFrame(rows, columns=cols)
    # print(df.to_html(index=False))

    # DataFrame을 table tag로 만들기
    if not df.empty:
        jikwondata = df[["직원번호","직원명","부서명","부서전화","연봉"]].to_html(index=False)
        # jikwondata = df.to_html(index=False)
    else:
        jikwondata = "직원 정보가 없어요"
    # print(jikwondata)

    if not df.empty:
        stats_df = (
            df.groupby("직급")["연봉"]
            .agg(평균 = "mean", 표준편차 = lambda x:x.std(ddof=0))      #ddof=0(모표준편차),1(표본표준편차)
            .round(2)
            .reset_index()
            .sort_values(by = "평균", ascending=False)
        )
        stats_df["표준편차"] = stats_df["표준편차"].fillna(0)
        #print(stats_df.to_html(index=False))
        statsdata=stats_df.to_html(index=False)
    else:
        statsdata = "통계 대상 자료가 없어요"
    # print(jikwondata)

    # 부서별 직급별 직원 수 교차표 
    if not df.empty:
        crosst = pd.crosstab(
            index=df['부서명'], columns=df['직급'], margins=True, margins_name='합계'
        )
        crossdata =crosst.to_html() 

    else:
        crossdata = "교차표 예상자료가 없어요"

    # return render_template("dbshow.html",jikwondata = df.to_html(index=False))
    return render_template("dbshow.html", \
                        jikwondata = jikwondata, 
                        statsdata=statsdata,
                        crossdata=crossdata, 
                        dept=escape(dept)   #xss 방지
    )
```
> 📍 줄 위치: fprodb/app.py `config` 15~22행 / `get_connection` 24~25행 / `dbshow` 31~98행 / `dept` 34행 / 조건부 `where` 43~45행 / `cur.description` 54행 / `DataFrame` 56행 / `to_html` 61행 / `groupby` 69~74행 / `ddof=0` 70행 / `fillna(0)` 75행 / `crosstab` 84~86행 / 템플릿 전달 93~98행 / `escape(dept)` 97행

> 📂 **fprodb/templates/dbshow.html** — 원본 13~26행

```html
    <form action ="/dbshow" method="get">
        <label for="dept">부서명 :</label>
        <input type="text" name ="dept" placeholder="예) 총무부">
        <button type="submit">조회</button>
    </form>
    <hr>
    <h3>직원 목록</h3>
    {{jikwondata | safe}}

    <h3>직급별 연봉 통계</h3>
    {{statsdata | safe}}

    <h3>부서별 직급별 인원수</h3>
    {{crossdata | safe}}
```
> 📍 줄 위치: dbshow.html 검색 `form` 13~17행 / `jikwondata \| safe` 20행 / `statsdata \| safe` 23행 / `crossdata \| safe` 26행

### 🔧 pandas 코드, 각각 무슨 역할?

| 코드 | 역할 |
|---|---|
| `cols = [c[0] for c in cur.description]` | 쿼리 결과의 **열 이름**을 꺼냄 (`cur.description`의 각 항목 첫 번째 값) |
| `pd.DataFrame(rows, columns=cols)` | DB 결과를 table 모양(`DataFrame`)으로 만듦 |
| `df.to_html(index=False)` | `DataFrame`을 `<table>` HTML 문자열로 바꿈 (`index=False`는 맨 왼쪽 번호 열 제거) |
| `df.groupby("직급")["연봉"].agg(평균="mean", ...)` | **직급별로 묶어서** 연봉의 평균 등을 계산 |
| `lambda x: x.std(ddof=0)` | 표준편차. `ddof=0`은 **모표준편차**, `1`은 표본표준편차 (주석에 설명이 있음) |
| `pd.crosstab(index=..., columns=..., margins=True, margins_name='합계')` | 두 열을 교차해서 **개수표**를 만듦. `margins=True`는 합계 행·열 추가 |
| `{{ jikwondata \| safe }}` | 문자열 안의 HTML을 **escape하지 않고** 그대로 출력 (이게 없으면 `<table>` 태그가 글자로 보임) |

### 응용 — 연봉 합계, 부서별 최고 연봉자, 직원 비율 (fprodbquiz)

같은 구조에 **더 많은 통계**를 붙인 연습문제였어요.

> 📂 **fprodbquiz/app.py** — 원본 65~107행

```python
    # 직급별 연봉 통계
    if not df.empty:
        stats_df = (
            df.groupby("직급")["연봉"]
            .agg(합계="sum", 평균="mean")
            .round(2)
            .reset_index()
            .sort_values(by='평균', ascending=False)
    )
        statsdata = stats_df.to_html(index=False)
    else:
        statsdata = "통계 대상 자료가 없어요"
        

    # 성별 직급별 직원 수 교차표 
    if not df.empty:
        crosst = pd.crosstab(
            index=df['성별'], columns=df['직급'], margins=True, margins_name='합계'
        )
        crossdata = crosst.to_html()
    else:
        crossdata = "교차표 대상 자료가 없어요"


    # 부서별 최고 연봉자
    if not df.empty:
        maxpay = df.groupby('부서명')['연봉'].max()      # 최댓값
        top_df = pd.merge(df, maxpay, on=['부서명', '연봉'])        # 부서명과 연봉이 둘 다 같은 직원만 남김 inner join 같은느낌
        topdata = top_df[['부서명', '직원명', '직급', '연봉']].to_html(index=False)
    else:
        topdata = "최고 연봉자 자료가 없어요"



    #부서별 직원 비율 계산 : 전체 인원 대비 각 부서 인원 비율

    if not df.empty:
        total = len(pd.read_sql("select * from jikwon", get_connection())) #전체 가져오기 len(df) 쓰면 비율 이상하게 나옴
        dept_count = df.groupby('부서명')['직원명'].count() #부서별 직원 수
        dept_ratio = (dept_count / total * 100).round(2) #부서별 직원 비율 계산
        ratiodata = dept_ratio.reset_index().to_html(index=False)
    else:
        ratiodata = "비율 대상 자료가 없어요" 
```
> 📍 줄 위치: fprodbquiz/app.py 직급별 통계 66~76행 / 성별 교차표 80~86행 / 부서별 최고 연봉자 `merge` 90~95행 / 직원 비율 101~107행 / 전체 인원 `read_sql` 102행 / 부서별 인원 103행 / 비율 계산 104행

> 📂 **fprodbquiz/chart.py** — 원본 15~42행 (`import`와 DB 설정은 앞쪽에서 생략)

```python
try:
    conn = pymysql.connect(**config)
    sql = """
    select busername 부서명, jikwonpay 연봉
    from jikwon inner join buser
    on jikwon.busernum=buser.buserno
    """
    df = pd.read_sql(sql, conn)

    buser_pay = df.groupby('부서명')['연봉'].agg(['sum', 'mean'])
    buser_pay.columns = ['연봉합', '연봉평균']
    print(buser_pay)

    # 세로 막대 그래프 
    buser_pay.plot(kind='bar', rot=0)
    plt.title('부서명별 연봉합, 평균')
    plt.xlabel('부서명')
    plt.ylabel('연봉')
    plt.tight_layout()

    fig = plt.gcf()
    plt.show()
    fig.savefig('static/image/buser_pay.png')

except Exception as e:
    print('처리 오류:', e)
finally:
    conn.close()
```
> 📍 줄 위치: chart.py `port` 11행 / `try` 15행 / `read_sql` 22행 / `groupby ... agg` 24행 / `plot(kind='bar')` 29행 / `savefig` 37행 / `finally` 41~42행

### iris 데이터 — 차트를 이미지로, 또는 JavaScript로

> 📂 **fpro_pandas_iris/app.py** — 원본 14~57행 / **templates/show2.html** — 원본 21~49행

```python
BASE_DIR = Path(__file__).resolve().parent      # 현재 파일의 경로
STATIC_DIR = BASE_DIR / "static" / "images"
STATIC_DIR.mkdir(parents=True, exist_ok=True)

df = sns.load_dataset("iris")                   # 1회만 실행

@app.get("/")
def main():
    return render_template("main.html")

@app.get("/showdata")
def showdata():
    # print(df.head())
    irisdata = df.to_html()

    # pie chart 생성 및 저장(서버에서 자체 출력 X)
    counts = df["species"].value_counts().sort_index()

    plt.figure()
    counts.plot.pie(autopct="%1.1f%%", startangle=90, ylabel="")
    plt.tight_layout()

    img_path = STATIC_DIR / "fpro_pandas.png"
    plt.savefig(img_path, dpi = 130)        # 해상도
    plt.close()         # 메모리 지원 해제

    return render_template("show.html",
                        irisdata=irisdata,
                        piechart = "images/fpro_pandas.png"
    )
@app.get("/showdata2")
def showdata2():
    irisdata = df.to_html()
    counts = df["species"].value_counts().sort_index()

    # chart.js에 전달할 데이터
    labels = counts.index.to_list()         # js에서 읽기 위함
    values = counts.tolist()

    return render_template("show2.html",
                        irisdata=irisdata,
                        labels = labels,
                        values = values
    )
```
```javascript
    <script>
        // py가 전달한 데이터
        const labels = {{labels | tojson}};
        const values = {{values | tojson}};

        const ctx = document.getElementById('irisChart');
        new Chart(ctx, {
            type:'pie',
            data:{
                labels:labels,
                datasets:[{
                    data:values,
                    backgroundColor:[
                        'steelblue','orange','lightgreen'
                    ]
                }]
            },
            options:{
                responsive:true,
                maintainAspectRatio:false,
                
                plugins:{
                    legend:{
                        position:'bottom'
                    }
                }
            }
        });
    </script>
```
> 📍 줄 위치: fpro_pandas_iris/app.py `STATIC_DIR` 14~16행 / `load_dataset` 18행 / `showdata` 24~43행 / `plt.savefig` 37행 / `plt.close` 38행 / `showdata2` 44~57행 / `labels`, `values` 50~51행, show2.html `tojson` 23~24행 / `new Chart` 27행

| | `/showdata` (정적) | `/showdata2` (동적) |
|---|---|---|
| 차트를 만드는 곳 | **서버**에서 `matplotlib`이 PNG로 저장 | **브라우저**에서 `Chart.js`가 그림 |
| 서버가 넘기는 것 | 이미지 파일 경로 | `labels`, `values` (JSON으로) |
| 템플릿에서 | `<img src="{{url_for('static', filename=piechart)}}">` | `{{ labels \| tojson }}`으로 JavaScript 변수에 넣음 |

`plt.savefig(...)` 뒤의 `plt.close()`는 만든 그림을 **메모리에서 해제**하는 코드예요. 서버처럼 오래 켜져 있는 프로그램에서는 안 닫으면 그림이 계속 쌓입니다. `matplotlib.use("Agg")`는 창을 띄우지 않고 이미지 파일로만 저장하는 방식(주석: "이미지 저장시 오류 방지용")이에요. 두 화면 모두 `iris` 데이터 150행을 table로 보여 주고, 꽃 종류별 건수를 **`setosa` / `versicolor` / `virginica`가 각각 50개씩(33.3%)** 인 파이 차트로 그려 줬습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`dept=escape(dept)`는 쓰이지 않는다.** fprodb 97행은 입력한 부서명을 `escape`해서 템플릿에 넘기는데(주석: "xss 방지"), `dbshow.html`에는 `{{dept}}`를 쓰는 곳이 없어요. 그래서 이 `escape`는 하는 일이 없고, 검색 후 **입력칸이 비워져서** 방금 무엇을 검색했는지도 안 보였습니다. 방명록(02)처럼 `<input name="dept" value="{{ dept }}">`로 쓰면 둘 다 해결돼요. (Jinja2는 `{{ }}`에서 자동으로 escape하니 `escape`를 따로 부르지 않아도 안전합니다.)
- **`| safe`는 위험한 표시인데, 여기서는 괜찮았다.** `| safe`는 escape를 끄는 거라 조심해야 하는데, `to_html()`은 **셀 값과 머리글을 먼저 escape해서** 내보내요. `<script>x</script>`를 담은 `DataFrame`을 `to_html()`로 바꿨더니 `&lt;script&gt;x&lt;/script&gt;`로 나왔습니다. 그래서 `to_html()`의 결과에 한해서는 `| safe`가 안전하지만, **직접 만든 HTML 문자열에 `| safe`를 쓰면 위험**하다는 걸 구분해야 해요.
- **`fillna(0)`는 `ddof=0`이면 필요 없다.** 75행에서 표준편차의 빈 값을 0으로 채우는데, 직급에 사람이 **한 명뿐**이면 표본표준편차(`ddof=1`)는 `NaN`이지만 `ddof=0`은 `0.0`이에요. 직접 계산해 보니 `ddof=1`이면 한 명뿐인 직급이 `nan`, `ddof=0`이면 `0.0`이었어요. 그래서 `ddof=0`인 지금은 `fillna(0)`이 하는 일이 없습니다. 주석의 "ddof=0(모표준편차), 1(표본표준편차)"를 바꿔 보면 이유가 보여요.
- **비율 표의 열 이름이 "직원명"이다.** fprodbquiz의 부서별 직원 비율 표는 머리글이 `부서명 | 직원명`으로 나왔고, 그 아래 값은 `40.0`, `20.0`같은 **비율(%)** 이에요. `dept_count`가 `['직원명'].count()`의 결과라서 이름표가 `직원명`으로 남은 거예요. `.rename("비율(%)")`를 붙이면 알아보기 쉬워집니다.
- **`pandas`가 경고를 낸다.** `pd.read_sql(sql, conn)`에 `pymysql` 연결을 그대로 넘기면 `UserWarning: pandas only supports SQLAlchemy connectable ...` 경고가 떠요 (app.py 102행, chart.py 22행). 동작은 하지만, 102행은 `get_connection()`으로 만든 연결을 **닫지 않기도** 해요. `with get_connection() as conn:`으로 감싸면 둘 다 정리됩니다.
- **차트 이미지가 있어야 할 폴더가 없다.** `chart.py`는 37행에서 `static/image/buser_pay.png`로 저장하고 `dbshow.html`이 그 이미지를 불러오는데, 제가 본 `fprodbquiz` 폴더에는 `static` 폴더가 **없었어요.** 폴더 없이 실행해 보니 `[Errno 2] No such file or directory: 'static/image/buser_pay.png'`가 `처리 오류:`로 출력됐고, `static/image`를 만들어 주면 저장이 됐습니다. `matplotlib`의 `savefig`는 폴더를 **만들어 주지 않아요.** (`fpro_pandas_iris`는 14~16행에서 `STATIC_DIR.mkdir(parents=True, exist_ok=True)`로 폴더를 먼저 만들어서 이 문제가 없어요.)
- **`chart.py`의 DB 포트가 `app.py`와 다르다.** `app.py`는 `3305`, `chart.py`는 `3306`이에요. 서로 다른 DB를 쓰는 게 아니라면 같은 값이어야 해서, `chart.py`도 환경 변수에서 읽게 바꿀 후보입니다. 또 DB 연결 자체가 실패하면 `finally`의 `conn.close()`가 `conn`을 못 찾아서 `NameError`가 **한 번 더** 났어요(원래 오류가 가려져요). `conn = None`을 `try` 앞에 두면 막을 수 있습니다.
- **`/showdata2`의 제목이 "(정적)"이다.** show2.html 16행은 `Chart.js`로 그리는 **동적** 차트인데 제목이 `꽃 종류별 건수 파이 차트(정적)`로 복사된 채 남아 있었어요.
- **`/showdata`를 열 때마다 그림을 다시 만든다.** 파일의 수정 시간이 요청할 때마다 바뀌었어요. 같은 데이터인데도 매번 다시 그리고 저장하니, 서버가 데이터를 읽는 시점에 한 번만 만들거나 이미 있으면 건너뛰게 할 수 있어요. (읽다가 든 생각: 여러 사람이 동시에 `plt.figure()`를 쓰면 서로의 그림이 섞일 수도 있을 것 같은데, 이건 실행으로 확인하지 못했어요.)
- **`malgun gothic` 글꼴이 없는 환경이 있다.** `plt.rc('font', family='malgun gothic')`는 **Windows에 기본으로 있는 글꼴**이라, 제 Linux 환경에서는 `findfont: Font family 'malgun gothic' not found.`가 계속 출력됐어요(차트에 한글이 없으면 화면은 멀쩡해요). `chart.py`가 쓰는 `koreanize_matplotlib`은 한글 글꼴을 자동으로 잡아 주는 라이브러리라서, 환경에 상관없이 쓰기에는 그쪽이 편해 보였어요.

**🐸 느낀 점**: SQL에서 `GROUP BY`로 하던 일을 `pandas`의 `groupby`로 다시 하니까 **같은 결과가 두 가지 방법으로 나온다**는 게 재밌었어요. 그리고 `to_html()`이 알아서 escape해 준다는 걸 확인하기 전에는 `| safe`가 무서웠는데, "믿어도 되는 문자열인지"를 **출처별로 따져 보는 습관**이 필요하다고 느꼈습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| `pymysql`로 DB에 연결하고 `DictCursor`, `commit`, `rollback`, `finally`를 설명할 수 있다 | 🟢 |
| 환경 변수(`os.getenv`, `.env`)로 접속 정보를 분리하는 이유를 설명할 수 있다 | 🟡 |
| 서버 렌더링 CRUD(목록·추가·수정·삭제)를 만들 수 있다 | 🟢 |
| 서버와 브라우저의 입력 검사가 왜 둘 다 필요한지, 서버 검사에서 빠뜨리기 쉬운 곳을 짚을 수 있다 | 🟡 |
| `LIKE`로 부분 검색을 하고 parameter binding·템플릿 escape의 역할을 설명할 수 있다 | 🟢 |
| `session`으로 로그인 상태를 확인하고, "로그인"과 "권한"의 차이를 설명할 수 있다 | 🟡 |
| REST의 GET·POST·PUT·DELETE와 상태 코드(400, 404, 415, 500)를 연결해서 말할 수 있다 | 🟡 |
| `fetch`와 `axios`로 JSON을 받아 table을 그리고, 오류 처리의 차이를 설명할 수 있다 | 🟡 |
| `pandas`의 `groupby`, `crosstab`, `merge`를 써서 통계를 만들 수 있다 | 🟡 |
| 차트를 서버(`matplotlib`)와 브라우저(`Chart.js`)에서 각각 만드는 차이를 설명할 수 있다 | 🟢 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

이번 주에 만든 **REST API**(`GET /api/...`로 JSON을 돌려주는 서버)가 AI 서비스의 가장 흔한 모양이에요. 예를 들어 탐지 모델이 낸 결과를 서버가 JSON으로 돌려주고, 상황판 화면이 `fetch`로 받아 그리는 구조와 똑같습니다. 그리고 **오류도 약속된 형태로 돌려주는 것**(400·404 + 이유가 담긴 JSON)이 중요하다는 걸 이번 삽질에서 많이 봤어요. 화면이 조용히 멈추거나 `None`이 돌아오는 서버는 관제 같은 곳에서는 위험하니까요.

두 번째는 **접근 제어**예요. `/gogek/2`처럼 주소의 번호만 바꿔도 다른 사람의 자료가 보이는 IDOR는, 방산처럼 **"누가 어떤 자료를 볼 수 있는가"가 엄격한 곳**에서는 반드시 막아야 하는 문제라고 느꼈어요. 로그인 확인과 권한 확인은 서로 다른 일입니다.

마지막으로 **데이터를 요약해서 보여 주는 일**(`groupby`, `crosstab`, 차트)은 센서나 탐지 기록이 쌓였을 때 "한눈에 보는 현황"을 만드는 기본기예요. 그리고 `DB_HOST` 하나가 사용자·비밀번호까지 덮어쓰던 오타나, 코드에 박힌 비밀 키처럼 **눈에 안 띄는 설정 실수**가 시스템 전체의 신뢰를 흔들 수 있다는 점도 기억하려고 합니다.

## NEXT

Flask 두 회차를 마쳤습니다. 다음 WEEK에서 이어서 정리해 보겠습니다. 🐸
