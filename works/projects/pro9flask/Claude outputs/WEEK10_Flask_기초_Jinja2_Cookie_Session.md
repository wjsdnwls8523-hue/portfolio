> ⚠️ **이 문서의 `📂` `📍` 표시와 아래 메모·파일 색인은 정리용 참고입니다. 네이버 블로그에 올릴 때는 지우세요.**
> - `📂`은 "이 코드가 어느 폴더의 어느 파일 것인지", `📍`은 "그 파일의 몇 행인지"를 적은 **개인용 태그**예요. 코드 블록이 원본 그대로인지, 골라서 줄인 건지도 `📂` 줄에 적었습니다. 폴더 이름은 프로젝트 폴더(`fpro1`, `fpro2` …) 기준입니다.
> - **비밀 값은 코드 블록에서 바꿔 적었어요.** `app.secret_key`의 실제 값은 `"여기에_비밀키"`로, `fpro3`의 예제에 들어 있던 본명(`우진이`)과 주소는 `피터`·`○○구 ○○동`으로 바꿨어요. (`fpro4/app.py`의 `users` 리스트에도 이름이 들어 있는데 글에는 옮기지 않았습니다.) `fpro4/templates/base.html`의 바닥글에는 **작성자 이름·회사명·전화번호**가 들어 있는데, 그 줄은 글에 옮기지 않았어요.
> - **모든 앱을 직접 실행해서 결과를 확인했습니다.** Flask 3.1.3 + Chromium 환경에서 돌렸고, 쿠키·세션은 브라우저로 클릭해서(또는 Flask 테스트 클라이언트로) 확인했어요. CDN(Bootstrap)은 막혀서 불러오지 못했는데, 이 글의 내용에는 영향이 없었습니다.
> - **"오늘의 삽질"은 직접 겪은 일이 아니라, 코드를 읽고 실행해 보고 발견한 것**이에요. **"🐸 느낀 점"** 도 코드를 보고 쓴 초안이니 실제와 다르면 고쳐 쓰세요.
> - 폴더 이름의 `fpro` 뒤 숫자는 공부한 순서로 보고 WEEK 10에 `fpro1`~`fpro9cart`, WEEK 11에 `fpro10db`~`fpro_pandas_iris`를 나눠 담았습니다. 나누는 기준을 바꾸고 싶으시면 말씀해 주세요.

> 📂 **파일 → 글의 어느 부분 → 한 줄 역할** (나만 보는 색인)
>
> | 글의 부분 | 폴더 / 파일 | 한 줄 역할 |
> |---|---|---|
> | 01 | `fpro1/app.py` | Flask 첫 서버: `@app.route`, URL 변수, `waitress`로 실행 |
> | 01 | `fpro2/app.py` | `/login` GET(폼) / POST(처리), `request.form`, `make_response` |
> | 02 | `fpro3/app.py`, `templates/hello.html`, `my.html`, `static/images/tank.jpeg` | `render_template`로 변수 넘기기, `static` 이미지 |
> | 02 | `fpro4/app.py`, `templates/base.html` | 템플릿 상속(`extends` / `block`), 사용자 정의 filter |
> | 02 | `fpro4/templates/condition.html`, `loop.html`, `filter.html` | Jinja2 `if` / `for` / filter |
> | 03 | `fpro5getpost/app.py`, `templates/get_form.html`, `get_result.html` | GET 방식: `request.args` |
> | 03 | `fpro5getpost/templates/post_form.html`, `post_result.html` | POST 방식: `request.form`, JS 검증 + `requestSubmit()` |
> | 04 | `fpro6cookie/app.py` | 쿠키 저장·읽기·삭제, `set_cookie` 옵션 |
> | 04 | `fpro7cookie/app.py`, `templates/login.html` | 쿠키로 로그인 상태 + 방문 횟수 기억 |
> | 05 | `fpro8session/app.py`, `templates/setos.html`, `showos.html` | `session`, `secret_key`, 5초 만료 |
> | 06 | `fpro9cart/app.py`, `templates/cart.html`, `products.html` | `session`에 장바구니 dict 저장 |

---

# WEEK 10 — Flask 기초: 서버를 Python으로 직접 만들고, Jinja2와 Cookie·Session까지

안녕하세요, 개구리연구소장 피터입니다 🐸

WEEK 09까지는 브라우저 안에서 움직이는 JavaScript였어요. 이번 주부터는 **서버 쪽을 Python으로 직접 만드는 Flask**를 배웠습니다. WEEK 08에서 CGI로 `.py` 파일을 실행시켜 HTML을 만들던 걸 기억하시나요? Flask는 그걸 "주소(URL)마다 함수 하나"로 깔끔하게 정리해 주는 도구였어요. 이번 회차는 Flask 학습 2주 중 **앞쪽 절반**으로, 서버 만들기부터 템플릿, GET / POST, 그리고 Cookie와 Session(장바구니)까지입니다 ㅋㅋㅋ

## 이번 주에 다룬 것들

- Flask 앱 만들기: `Flask(__name__)`, `@app.route`, URL 변수 `<name>`
- 개발용 서버(`app.run`)와 실무용 서버(`waitress`)
- `request.form`, `make_response`로 로그인 폼 처리
- Jinja2 템플릿: `render_template`, `static` 폴더, 템플릿 상속, `if` / `for` / filter
- GET 방식(`request.args`)과 POST 방식(`request.form`)
- Cookie: `set_cookie`, `request.cookies`, `delete_cookie`, 방문 횟수 기억
- Session: `secret_key`, 만료 시간, 장바구니 만들기

---

## 01. 첫 Flask 서버 — 주소마다 함수 하나

Flask는 **웹 서버(WAS)를 Python 코드로 만드는 라이브러리**예요. WAS는 "Python 프로그램 코드를 실행해서 요청을 처리하는 서버"라고 파일에 적혀 있었습니다. 핵심은 `@app.route("주소")` 아래에 함수를 붙이는 것 하나였어요.

> 📂 **fpro1/app.py** — 원본 3~32행 (거의 전체)

```python
from flask import Flask  #웹 서버(WAS, Application Server) 생성에 필요 
#WAS :py 프로그램 코드를 실행해서 요청을 처리하는 서버 

#Flask 기본 웹 서버는 실무형 x, 개발 학습용 - light-weight server
#실무형 서버: gunicorn, waitress, Nginx...
from waitress import serve   #waitress 서버 서비스 용 


app = Flask(__name__); # Flask 객체 생성. 현재 모듈의 이름을 생성자에 저장

@app.route("/") #URL 매핑(라우팅). 클라이언트 요청이 '/'일 때 아래 함수
def abc(): #클라이언트 요청을 처리하는 핸들러 함수
    return "<h2>안녕하세요</h2> 반가워요"; # 클라이언트 브라우저에 반환(전송)

@app.route("/about")
def about():
    return "플라스크에 대해 ...";

@app.route("/user/<name>") #URL에 변수에 값이 담긴 경우
def user(name):
    return f"네 친구 {name}";

if __name__ == '__main__':
    #app.run() #실습용 기본서버로 서비스 실행 
    #app.run(debug=False, host='0.0.0.0', port=5000); 위와 동일 
    #app.run(debug=True, host='0.0.0.0', port=5000);

    #waitress 서버 사용 시 
    print("웹 서버 서비스 중 ...");
serve(app=app,host='0.0.0.0', port=8000 );
```
> 📍 줄 위치: fpro1/app.py `import Flask` 3행 / `waitress` import 8행 / `app = Flask(__name__)` 11행 / `/` 라우트 13~15행 / `/about` 17~19행 / `/user/<name>` 21~23행 / `if __name__` 25행 / `print` 31행 / `serve(...)` 32행

`@app.route("/")`는 "클라이언트가 `/`를 요청하면 아래 함수(핸들러)를 실행해라"라는 **URL 매핑(라우팅)** 이에요. `/user/<name>`처럼 주소 안에 `<name>`을 넣으면 그 자리의 값이 함수의 인자 `name`으로 들어옵니다. `/user/피터`를 요청하면 `네 친구 피터`가 돌아와요.

### 🔧 서버를 켜는 설정들, 각각 무슨 역할?

| 코드 | 역할 |
|---|---|
| `Flask(__name__)` | Flask 앱 객체 생성. `__name__`은 "현재 모듈 이름"이고, Flask가 이걸로 `templates` / `static` 폴더 위치를 찾음 |
| `app.run()` | Flask에 **기본으로 들어 있는 개발용 서버** 실행. 주석에도 "실무형 x, 학습용(light-weight)"이라고 적혀 있음 |
| `debug=True` | 개발 모드. 코드를 고치면 서버가 자동으로 다시 시작되고, 오류 때 자세한 화면이 뜸 |
| `host='0.0.0.0'` | **모든 네트워크 주소에서** 접속을 받음. 안 쓰면 내 컴퓨터(`127.0.0.1`)에서만 접속 가능 |
| `port=5000` | 서버가 기다리는 포트 번호 |
| `serve(app, host, port)` | `waitress`라는 **실무용 서버**로 같은 앱을 실행. 주석에 `gunicorn`, `waitress`, `Nginx`가 실무형으로 적혀 있음 |

### 로그인 폼 만들기 — 같은 주소, 다른 method

다음 파일은 **한 주소(`/login`)가 GET이냐 POST냐에 따라 다르게 동작**하는 예제였어요. GET이면 입력 폼을 보여 주고, 폼에서 POST로 보내면 값을 받아 처리합니다.

> 📂 **fpro2/app.py** — 원본 1~40행 (전체)

```python
from flask import Flask, request, make_response
#request : 현재 들어온 HTTP 요청 정보(파라미터, 폼, 헤더, 쿠키 ...)를 담는 객체 
#make_response : 응답 객체를 직접 만들어 반환할 때 사용하는 함수

app = Flask(__name__)

@app.route('/')
def home():
    return "<h2>홈페이지</h2><p>/login으로 이동해 보세요</p>"  # 닫는 태그를 </h2>로 수정

@app.route("/login", methods=["GET", "POST"])  # method -> methods(복수형)로 수정
def login():
    if request.method == "GET":  # GET 요청이면
        return """
            <h2>로그인 페이지</h2>
            <form action="/login" method="post">
                사용자명 :
                <input type="text" name="username" placeholder="사용자 이름 입력">
                <button type="submit">로그인</button>
            </form>
            <p>POST 요청시 username 값을 서버가 받아 처리 ~~~</p>
        """
    elif request.method == "POST":
        user = request.form.get("username", "").strip()

        if not user:
            return "사용자 이름을 입력하세요<br><a href='/login'>로그인하기</a>"

        # 정상 입력 시 = 로그인 성공 메세지 출력
        message = f"""
            <h2>로그인 성공</h2>
            <p>안녕하세요 {user}회원님. 준비된 서비스 마음껏 즐기세요</p>
            <a href='/'>메인으로 이동</a>
        """
        return make_response(message, 200)  # 전송 메세지, HTTP상태코드 (elif 블록 안으로 들여쓰기 맞춤: 8칸)
    else:
        return make_response("잘못된 요청", 405)  # else는 if/elif와 같은 4칸, 이 return은 else 안쪽 8칸

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```
> 📍 줄 위치: fpro2/app.py `route("/login", methods=...)` 11행 / GET 분기 13~22행 / POST 분기 23~35행 / `request.form.get` 24행 / 빈 값 검사 26~27행 / 응답 문자열 30~34행 / `make_response` 35행 / `else` 36~37행

| 요청 | 하는 일 |
|---|---|
| GET `/login` | 입력 폼이 든 HTML을 돌려줌. 폼의 `method="post"`가 다음 요청을 POST로 만듦 |
| POST `/login` | `request.form.get("username", "")`로 입력값을 꺼내 `strip()`. 비었으면 안내, 있으면 `make_response(메시지, 200)`으로 성공 응답 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`serve(...)`가 `if __name__ == '__main__':` 밖에 있다.** fpro1의 32행은 들여쓰기가 없어서 `if` 블록 안에는 `print` 한 줄만 있어요. Python의 `ast`로 구조를 확인했더니 `serve(...)`는 **모듈 맨 바깥**에 있었습니다. 그래서 `python app.py`로 켜면 우연히 잘 돌지만, 다른 파일에서 `import app`만 해도 **서버가 켜져서 멈춰 버려요.** 실제로 `import app`을 실행해 보니 끝나지 않고 걸려 있었습니다. `if` 안으로 들여써야 "직접 실행할 때만 서버를 켠다"는 뜻이 돼요.
- **fpro2의 `else`(405)는 도달할 수 없다.** `methods=["GET", "POST"]`로 정했기 때문에 PUT 같은 요청은 함수에 오기 **전에** Flask가 먼저 405를 돌려줘요. `PUT /login`을 보내 봤더니 405가 바로 나왔습니다. `else` 줄은 방어 코드로는 남겨도 되지만, 실제로 실행되지는 않아요.
- **입력값이 그대로 HTML에 들어간다.** 30~34행은 `f"""...{user}..."""` 문자열을 그대로 응답으로 돌려줘요. `username`에 `<script>alert(1)</script>`를 넣어 POST해 봤더니 응답에 **태그가 그대로** 들어 있었습니다. 이 방식은 Jinja2 템플릿을 거치지 않아서 자동 escape가 없어요. 아래 02에서 `render_template`을 쓰면 어떻게 다른지 이어서 볼게요.

**🐸 느낀 점**: 파일 하나에 `@app.route`와 함수만 있으면 서버가 된다는 게 처음엔 신기했어요. WEEK 08에서 CGI 파일마다 shebang을 넣고 실행 권한을 줬던 것에 비하면 "주소 → 함수" 연결이 코드 안에서 눈에 보이니까 훨씬 이해하기 쉬웠습니다.

---

## 02. Jinja2 템플릿 — HTML에 Python 값을 끼워 넣기

위처럼 HTML을 Python 문자열로 쓰면 금방 지저분해져요. 그래서 **HTML 파일(템플릿)을 따로 두고 값만 채워서** 돌려주는 `render_template`을 배웠습니다. 이때 쓰는 템플릿 엔진이 **Jinja2**예요.

> 📂 **fpro3/app.py** — 원본 11~27행 (이름·주소는 글에서 바꿔 적음)

```python
from flask import Flask, render_template 

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html");

@app.route("/hello")
def hello():
    name ="피터";
    addr ="○○구 ○○동 123";
    return render_template("hello.html", name=name,juso=addr);

@app.route("/world")
def world_image():
    return render_template("my.html")
```
> 📍 줄 위치: fpro3/app.py `import` 11행 / `home` 15~17행 / `hello` 19~23행 / 변수 전달 23행 / `world_image` 25~27행

> 📂 **fpro3/templates/hello.html** — 원본 10행 / **my.html** — 원본 10행

```html
<!-- hello.html: Python이 넘긴 name, juso를 {{ }}로 출력 -->
안녕, {{name}} {{juso}} 지역 날씨는 어떠니? {{name}}

<!-- my.html: static 폴더의 이미지 -->
<img src="/static/images/tank.jpeg" alt="전차일까 아이스크림일까" ...>
```
> 📍 줄 위치: hello.html 10행 / my.html `img` 10행

### 🔧 폴더마다 맡은 역할 (Flask 프로젝트 구조)

| 이름 | 역할 |
|---|---|
| `app.py` | **Entry point.** 라우팅과 서버 실행을 담당하는 파일 (파일 맨 위 주석에도 "Flask app의 Entry point"라고 적혀 있음) |
| `templates/` | `render_template("파일명")`이 **HTML 템플릿을 찾는 폴더.** 이름이 정해져 있음 |
| `static/` | 이미지·CSS·JS 같은 **그대로 내려주는 파일** 폴더. 브라우저에서는 `/static/...` 주소로 접근 |
| `{{ 변수 }}` | Jinja2에서 Python이 넘긴 **값을 출력**하는 자리 |

`render_template("hello.html", name=name, juso=addr)`처럼 쓰면 `name`, `juso`라는 이름으로 템플릿에 값이 전달돼요. 함수 인자의 **왼쪽 이름(`juso=`)이 템플릿에서 쓰는 이름**이라는 점이 포인트였습니다.

### 템플릿 상속 — 공통 머리글·바닥글은 한 번만

다음 프로젝트(fpro4)에서는 여러 페이지가 **같은 머리글·바닥글**을 쓰도록 `base.html`을 만들고, 각 페이지가 그걸 **상속**했어요.

> 📂 **fpro4/templates/base.html** — 원본 6~8행, 15~17행 (머리글 `<h2>`와 바닥글은 생략)

```html
    <title>{% block title %}기본 제목{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" 
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.min.js" integrity="sha384-G/EV+4j2dNv+tEPo3++6LCgdCROaejBqfUeNjuKAiuXbjrxilcCdDz6ZAVfHWe1Y" crossorigin="anonymous"></script>

<!-- ... (중간 생략) -->

    {% block content %}
        본문내용    
    {% endblock %}
```
> 📍 줄 위치: base.html `block title` 6행 / Bootstrap `link` 7행 / Bootstrap `script` 8행 / `block content` 15~17행

> 📂 **fpro4/templates/loop.html** — 원본 1~14행 (전체)

```html
{% extends "base.html" %} <!-- 상속을 받는다 -->

{% block title %}반복문{% endblock %}

{% block content %}
    <h3>반복문 예제</h3>
    <ul>
        {% for user in users %}
        <li>{{loop.index}}번째 사람 : {{user}}</li>
        {% endfor %}
    </ul
    <p>총 인원 수: {{users | length}}</p>
    
    {% endblock %} 
```
> 📍 줄 위치: loop.html `extends` 1행 / `block title` 3행 / `block content` 5행 / `for` 8행 / `loop.index` 9행 / `endfor` 10행 / `</ul` 11행 / `length` 12행 / `endblock` 14행

### 🔧 템플릿 상속 문법, 각각 무슨 역할?

| 문법 | 역할 |
|---|---|
| `{% extends "base.html" %}` | 이 템플릿은 `base.html`을 **물려받는다**는 선언. 맨 위에 와야 함 |
| `{% block title %}...{% endblock %}` | 부모의 `block title` 자리를 **자식이 채우는** 부분 (안 채우면 부모의 기본값 `기본 제목`) |
| `{% block content %}` | 페이지마다 달라지는 본문 영역 |
| `{% for user in users %}` | 리스트를 돌며 반복. 안에서 `loop.index`(1부터 시작하는 번호)를 쓸 수 있음 |
| `{{ users \| length }}` | `\|`(파이프)로 **filter** 적용. `length`는 개수 |

### 조건문과 filter

> 📂 **fpro4/templates/condition.html** — 원본 8~16행 / **filter.html** — 원본 8~11행

```html
    {% if score >=90 %}
        <p style="color:blue;">성적 : {{score}} -> A 등급</p>
    {% elif score >=80 %} 
        <p style="color:green">성적 : {{score}} -> B 등급</p>
    {% else  %} 
        <p style="color:red">성적 : {{score}} -> C 등급</p>


    {% endif %}
```
```html
    대문자로 {{message | upper}}<br>
    첫글자만 대문자로 : {{message | capitalize}}<br>
    단어별 첫 글자 대문자 : {{message | title}}<br>
    가격은 {{price | format}}<br>
```
> 📍 줄 위치: condition.html `if` 8행 / `elif` 10행 / `else` 12행 / `endif` 16행, filter.html `upper` 8행 / `capitalize` 9행 / `title` 10행 / `format` 11행

`score`는 `app.py`에서 `85`로 넘기고 있어서 실행하면 `성적 : 85 -> B 등급`이 초록색으로 나왔어요. filter 결과는 이렇게 달랐습니다 (`message`는 `"hello flask jinja2"`, `price`는 `12345`).

| 코드 | 출력 |
|---|---|
| `{{message \| upper}}` | `HELLO FLASK JINJA2` |
| `{{message \| capitalize}}` | `Hello flask jinja2` (맨 앞 글자만 대문자) |
| `{{message \| title}}` | `Hello Flask Jinja2` (단어마다 대문자) |
| `{{price \| format}}` | `12,345` (직접 만든 filter) |

filter는 Jinja2에 없는 기능을 **내가 직접 만들어서 등록**할 수도 있었어요. 천 단위 쉼표가 기본으로 없어서 이렇게 만들었습니다.

> 📂 **fpro4/app.py** — 원본 19~28행

```python
@app.route("/filter")
def filter():
    message ="hello flask jinja2";
    price = 12345
    return render_template("filter.html", message=message,price=price)

#Jinja2에는 기본적으로 천단위 콤마가 없어서 직접 구현하거나 format 사용 가능
@app.template_filter('format')
def format_number(value):
    return format(value, ",") # 숫자 3자리마다 콤마출력
```
> 📍 줄 위치: fpro4/app.py `def filter` 20행 / `@app.template_filter('format')` 26행 / `format_number` 27~28행

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`base.html` 7행에 `>`가 빠져 있다.** `<link ... rel="stylesheet" ` 다음에 `>`가 없어서, 브라우저는 바로 아래 `<script ...>` 줄을 `link` 태그의 **속성**으로 읽어 버려요. 렌더링된 페이지를 Chromium에 넣고 `<head>`를 확인했더니 `link`의 속성 이름에 `<script`가 들어 있었고, **`<head>` 안의 `<script>`는 0개**였습니다. CSS 쪽은 `href`와 `rel`이 멀쩡해서 티가 안 나지만 **Bootstrap의 JavaScript는 불러와지지 않아요.**
- **`loop.html` 11행의 `</ul`도 `>`가 빠졌다.** 화면에는 똑같이 보이는데 DOM을 열어 보니 뒤에 오는 `<p>`가 같이 삼켜져서 "총 인원 수: 3" 글자가 `<p>`로 감싸지지 않고 그냥 글자로 들어가 있었어요(그 대신 빈 `<p>`가 하나 생겼습니다). **눈으로 보는 화면과 실제 HTML은 다를 수 있다**는 걸 다시 느꼈어요.
- **사용자 filter 이름을 `format`으로 지으면 기본 filter가 가려진다.** Jinja2에는 원래 `"%s-%s"|format(1, 2)` 같은 `format` filter가 있는데, `@app.template_filter('format')`로 같은 이름을 등록하면 Flask 앱 안에서는 내 함수가 대신 쓰여요. 실제로 `{{ "%s-%s"|format(1,2) }}`를 렌더링했더니 `format_number() takes 1 positional argument but 3 were given` 오류가 났습니다. `comma`처럼 겹치지 않는 이름이 안전해 보여요.
- **라우트 함수 이름 `filter`는 Python 내장 함수 `filter()`를 가린다.** 20행의 `def filter():`는 같은 파일 안에서 내장 `filter`를 쓸 수 없게 만들어요. 이 파일에서는 안 쓰니 문제는 없지만, URL 이름과 함수 이름은 별개라서 `def show_filter():`처럼 지어도 `@app.route("/filter")`는 그대로입니다.
- **`render_template`은 자동으로 escape해 준다.** 01의 문자열 방식과 달리, 템플릿의 `{{ }}`는 `<`, `>` 같은 글자를 안전한 문자로 바꿔서 출력해요. (WEEK 11 방명록에서 `<script>`를 넣어 직접 확인합니다.)

**🐸 느낀 점**: 템플릿 상속은 "공통 틀은 한 곳에, 다른 부분만 `block`으로" 라는 구조가 WEEK 08 CSS의 "공통 스타일은 한 곳에"와 닮았다고 느꼈어요. 그리고 `>` 하나가 빠져서 JavaScript가 조용히 안 불러와지는 걸 확인하면서, 눈에 안 띄는 오류일수록 **실행한 결과를 열어서 확인하는 습관**이 필요하다고 생각했습니다.

---

## 03. GET과 POST — 값을 어떻게 서버로 보낼까

같은 값을 서버로 보내도 **URL 뒤에 붙여 보내는 GET**과 **요청 본문에 담아 보내는 POST**가 있었어요. Flask에서는 꺼내는 방법도 달랐습니다.

> 📂 **fpro5getpost/app.py** — 원본 13~18행, 24~28행

```python
@app.route("/get_result")
def get_result():
    name = request.args.get("username") #get 방식 요청 자료 받기
    age = request.args.get("age") # '23' 문자 타입으로만 받기 
    age = age + "살"
    return render_template("get_result.html", name=name, age=age)

# ... (중간 생략)

@app.route("/post_result", methods=['POST'])
def post_result():
    name = request.form.get("username") #post방식 요청 자료 받기 #post일때는 form이다.
    email = request.form.get("email") # '23' 문자 타입으로만 받기 
    return render_template("post_result.html", name=name, email=email)
```
> 📍 줄 위치: fpro5getpost/app.py `get_result` 13~18행 / `request.args.get` 15~16행 / `age + "살"` 17행 / `post_result` 24~28행 / `methods=['POST']` 24행 / `request.form.get` 26~27행

> 📂 **fpro5getpost/templates/get_form.html** — 원본 13행, 16~20행을 옮김 / **post_form.html** — 원본 10~16행, 38~42행을 골라 순서를 바꿔 적음 (`<script>`를 `form` 뒤로, 검사 코드는 생략)

```html
<!-- get_form.html: 방법1 - 링크의 Query String / 방법2 - form -->
<a href ="/get_result?username=손오공&age=23">get으로 자료전달</a>
<form action="/get_result" method="get">
    이름 : <input type="text" name="username" value="사오정"><br>
    나이 : <input type="number" name="age" value="23"><br>
    <input type="submit" value="전송">
</form>
```

```html
<!-- post_form.html: 버튼 클릭 → JS가 검사 → requestSubmit()으로 전송 -->
<form action="/post_result" method="post" name="postform">
    이름 : <input type="text" name="username" id="username" value="손오공"><br>
    이메일 : <input type="text" name="email" id="email" value="abc@abc.com"><br>
    <input type="button" value="전송" id="btnSend">
</form>
<script>
    const form = document.querySelector("form[name='postform']")
    const btn = document.querySelector("#btnSend")
    btn.addEventListener("click", () => {
        form.requestSubmit(); //입력 자료 검증 후 자료 전송
    })
</script>
```
> 📍 줄 위치: get_form.html 링크 13행 / `form` 16~20행, post_form.html `querySelector` 10~11행 / `requestSubmit` 15행 / 검사 `submit` 이벤트 18~32행 / `form` 38~42행

| | GET | POST |
|---|---|---|
| 값을 보내는 곳 | URL 뒤 `?username=...&age=23` (Query String) | 요청 본문(body) |
| Flask에서 꺼내기 | `request.args.get("age")` | `request.form.get("email")` |
| 라우트 method | 기본값이라 안 적어도 됨 | `methods=['POST']`로 **명시** |
| 주로 하는 일 | **조회** | 입력·저장·로그인 |

POST 폼의 버튼이 `type="submit"`이 아니라 **`type="button"`** 이었던 게 눈에 띄었어요. 대신 클릭하면 JavaScript가 입력값을 검사하고, 통과하면 `form.requestSubmit()`으로 전송합니다. `requestSubmit()`은 `submit` 이벤트를 **일으켜서** 위의 검사 코드(18행)를 거치게 하는 방식이에요. 이름을 비우고 눌렀더니 `이름 입력` 경고가, 이메일에 `abc`를 넣었더니 `올바른 이메일 입력` 경고가 뜨고 **전송되지 않았습니다.**

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`age` 파라미터가 없으면 500 오류가 난다.** 17행 `age = age + "살"`은 `age`가 `None`이면 `TypeError`가 나요. 폼으로 보내면 `age`가 늘 오지만, 주소창에 `/get_result?username=a`처럼 직접 치면 **500 오류**가 났습니다. `request.args.get("age", "")`처럼 기본값을 주면 막을 수 있어요.
- **나이를 비워 보내면 "나이는 살"이 된다.** 폼의 `age`를 지우고 보냈더니 `age=`가 빈 문자열로 와서 화면에 `이름은 사오정이고 나이는 살`이 나왔어요. 오류는 아니지만 **값이 비었는지 확인하지 않아서** 이상한 문장이 만들어졌습니다.
- **검증이 브라우저에만 있다.** POST 쪽의 이름·이메일 검사는 전부 JavaScript라서, 서버로 직접 보내면 소용이 없어요. 빈 POST를 `/post_result`에 바로 보냈더니 서버는 거르지 않고 `이름 : None 이메일 : None`을 그대로 보여 줬습니다. WEEK 09.5의 "클라이언트 쪽 확인은 연습용일 뿐"이라는 이야기와 같은 맥락인데, 이제는 **서버(Flask) 쪽에서도 같은 검사를 해야 한다**는 게 구체적으로 보였어요. (WEEK 11 `fpro10db`에서는 서버에서도 검사해요.)
- **이메일 검사는 `@` 포함 여부뿐이다.** `email.includes("@")`로 확인하기 때문에 `@`만 넣어도 통과해요. 연습 코드로는 충분하지만 실제 서비스에서는 더 엄격한 검사가 필요합니다.

**🐸 느낀 점**: "GET은 조회, POST는 저장"이라는 말을 외우기만 했는데, 주소창에 값이 보이는 것과 안 보이는 것의 차이를 직접 눌러 보니 와닿았어요. 그리고 `request.args`와 `request.form`처럼 **어디서 꺼내느냐**가 method와 짝이라는 점도 헷갈리지 않게 됐습니다.

---

## 04. Cookie — 브라우저에 작은 값을 맡겨 두기

HTTP는 요청마다 새로 시작해서 서버가 "아까 그 사람"을 기억하지 못해요. 그래서 **서버가 값을 정해 주면 브라우저가 저장해 뒀다가, 다음 요청부터 자동으로 같이 보내주는** 쿠키(Cookie)를 배웠습니다.

> 📂 **fpro6cookie/app.py** — 원본 30~69행 (`HOME_HTML` 부분은 생략)

```python
@app.post("/set_cookie")
def set_cookie():
    # 쿠키 저장
    irum = request.form.get("name", "anomymous")

    #클라이언트 쿠키를 심으려면 응답 객체가 필요 
    #먼저 "read_cookie 페이지로 이동하라"는 redirect 객체를 만들고 
    #그 응답에 따라 쿠키를 추가한 뒤 브라우저에 돌려 줌
    #resp = make_response(redirect("/read_cookie"))
    resp = make_response(redirect(url_for("read_cookie"))) #위와 요청 방법 동일. url_for("함수명")

    resp.set_cookie( #브라우저에 쿠키 저장
        key="name", #쿠키이름
        value=irum, #사용자가 전송한 값을 쿠키에 저장
        max_age=60*5, #유효시간 - 5분뒤 만료. 일반적으로 1년 
        httponly=True, #JS에서 document.cookie로 접근 불가 
        samesite="Lax" #CSRF 공격 방지용, CSRF공격 : 사이트 간 요청 위조(해킹)
    )

    return resp #쿠키가 포함된 응답을 브라우저로 반환 
    #브라우저는 쿠키를 저장하고, redirect요청에 따라 read_cookie로 다시 요청함.

@app.get("/read_cookie")
def read_cookie():
    #브라우저가 요청에 실어 보낸 모든 쿠키 중에서 내 서버가 만든 쿠키(name)를 꺼냄 
    #만약 없으면 None을 반환(첫방문/만료/삭제된 경우)
    name = request.cookies.get("name")

    # 읽은 쿠키 html로 출력 
    return f"""
    <h3>쿠키 읽기</h3>
    <p>value 쿠키 값 :{name} </p>

"""
@app.get("/delete_cookie")
def delete_cookie():
    #쿠키 삭제 후 홈(/)으로 이동하기 위해  redirect 응답을 만듦
    resp = make_response(redirect(url_for("home")))
    resp.delete_cookie("name")
    return resp
```
> 📍 줄 위치: fpro6cookie/app.py `set_cookie` 라우트 30~49행 / `make_response(redirect(...))` 39행 / `resp.set_cookie(...)` 41~47행 / `read_cookie` 52~62행 / `request.cookies.get` 56행 / `delete_cookie` 라우트 64~69행 / `resp.delete_cookie` 68행

### 🔧 `set_cookie` 옵션, 각각 무슨 역할?

| 옵션 | 역할 |
|---|---|
| `key`, `value` | 쿠키 이름과 값 |
| `max_age=60*5` | 유효 시간(초). 5분 뒤 만료 (주석: "일반적으로 1년") |
| `httponly=True` | **JavaScript의 `document.cookie`로 못 읽게** 막음 |
| `samesite="Lax"` | 다른 사이트에서 몰래 보내는 요청에 쿠키가 딸려 가는 걸 줄임 (**CSRF** 방어용, 주석에 "사이트 간 요청 위조"라고 적혀 있음) |

흐름은 이렇습니다. 폼에서 POST → 서버가 쿠키가 붙은 `redirect` 응답 → 브라우저가 쿠키를 저장하고 `/read_cookie`로 다시 요청 → 이번엔 요청에 쿠키가 실려 있어서 `request.cookies.get("name")`으로 읽음. `make_response(redirect(...))`로 **응답 객체를 먼저 만들어야** 거기에 쿠키를 심을 수 있다는 게 포인트였어요.

### 쿠키로 만든 "로그인 + 방문 횟수"

> 📂 **fpro7cookie/app.py** — 원본 4행, 10~43행

```python
COOKIE_AGE = 60*60*24*7

# ... (중간 생략)

@app.get("/login")
def loginFunc():
    name = request.cookies.get("name")
    visits = request.cookies.get("visits")

    if name:
        visits = int(visits or "0") +1
        msg = f"안녕하세요. {name}님 {visits}번째 방문입니다."
    else:
        visits=None
        msg = "이름을 입력하면 방문 횟수를 쿠키로 기억합니다"

    resp=make_response(render_template("login.html", msg=msg, name=name, visits=visits))

    #로그인 상태면 visits 쿠키 갱신
    if name:
        resp.set_cookie("visits", str(visits), max_age=COOKIE_AGE, samesite='Lax')
    return resp

@app.post("/login")
def loginFunc2():
    name = (request.form.get("name") or "").strip()
    resp = make_response(redirect(url_for("loginFunc"))) #get 방식으로 /loginFunc 요청 
    resp.set_cookie("name", name, max_age=COOKIE_AGE,samesite="Lax")
    resp.set_cookie("visits","0",  max_age=COOKIE_AGE,samesite="Lax")
    return resp

@app.post("/logout")
def logoutFunc2():
    #쿠키 삭제 후 /login으로 이동 
    resp = make_response(redirect(url_for("loginFunc")))
    resp.delete_cookie("name")
    resp.delete_cookie("visits")
    return resp
```
> 📍 줄 위치: fpro7cookie/app.py `COOKIE_AGE` 4행 / GET `/login` 10~27행 / `visits` +1 16행 / 쿠키 갱신 25~26행 / POST `/login` 29~35행 / `set_cookie` 33~34행 / `logout` 37~43행 / `delete_cookie` 41~42행

> 📂 **fpro7cookie/templates/login.html** — 원본 12~24행

```html
    {% if not name %}
    <form acton="/login" method="post">
        <input type="text" name="name" placeholder="이름 입력">
        <button type="submit">로그인</button>

    </form>
    {% else %}
    <form acton="/logout" method="post">
        
        <button type="submit">로그아웃</button>

    </form>
    {% endif %}
```
> 📍 줄 위치: login.html `if not name` 12행 / 로그인 `form` 13행 / `else` 18행 / 로그아웃 `form` 19행 / `endif` 24행

쿠키가 없으면 로그인 폼을, 있으면 `안녕하세요. ○○님 N번째 방문입니다.`와 로그아웃 버튼을 보여 줘요. `/login`을 새로고침할 때마다 `visits` 쿠키가 1씩 늘었습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`acton`(오타) 때문에 로그아웃 버튼이 `/logout`으로 가지 않는다.** login.html 13행과 19행이 `action`이 아니라 `acton`이에요. HTML은 모르는 속성을 그냥 무시해서 오류가 안 나는데, `form`에 `action`이 없으면 **현재 주소(`/login`)로 전송**합니다. Chromium에서 직접 눌러 보니 `<form>`의 `action` 속성은 없고 `acton`만 있었고, 로그아웃 버튼을 눌렀을 때 서버로 간 요청은 `POST /logout`이 아니라 **`POST /login`** 이었어요. 그 결과 쿠키는 삭제된 게 아니라 `name`이 **빈 문자열**, `visits`가 `"0"`으로 바뀌었습니다.
- **그런데 화면에서는 로그아웃이 된 것처럼 보인다.** 이름이 빈 문자열이면 `if name:`이 거짓이라 로그인 폼이 다시 나오기 때문이에요. **오타가 있는데도 결과가 맞아 보여서** 지나치기 쉬운 버그였습니다. 개발자 도구의 Application → Cookies에서 값을 확인하면 바로 보여요.
- **쿠키 값을 HTML에 그대로 출력하고 있다.** fpro6의 `read_cookie`(59~63행)는 f-string 안에 `{name}`을 넣어서 돌려줘요. 쿠키 값에 `<script>alert(1)</script>`를 저장했더니 읽기 페이지의 응답에 **태그가 그대로** 들어 있었습니다. 01에서 본 것과 같은 문제예요. 쿠키는 사용자가 바꿀 수 있는 값이라서, 쿠키에서 읽은 값도 **입력값처럼 의심해야** 해요.
- **쿠키 기본 이름의 오타.** 33행의 기본값 `"anomymous"`는 `anonymous`의 오타예요. `name` 항목이 없는 POST를 보냈더니 쿠키 값이 그대로 `anomymous`로 저장됐어요. (입력칸을 비워서 보내면 항목은 오되 빈 문자열이라 이 기본값이 쓰이지 않습니다.)

**🐸 느낀 점**: `acton`을 찾아내고 나서, "화면이 맞아 보인다 ≠ 코드가 맞다"를 제대로 배웠어요. 요청 목록을 열어서 **실제로 어느 주소로 갔는지** 보는 게 이런 오타를 잡는 가장 빠른 방법이었습니다.

---

## 05. Session — 요청 사이에 상태를 기억하고, 값에는 서명을 붙이기

쿠키는 브라우저가 값을 그대로 들고 있어서 사용자가 마음대로 바꿀 수 있어요. 그래서 값에 **서명**을 붙여 위조를 막는 **세션(session)** 을 배웠습니다. 파일의 설명은 "일정 시간 동안 동일 사용자(브라우저)와 일련의 요청을 하나의 상태로 보고 그 상태를 유지시키는 기술"이었어요.

> 📂 **fpro8session/app.py** — 원본 11~16행, 22~45행

```python
#Flask는 세션 사용을 위해 secret_key 설정이 필요
app.secret_key="임의의_긴_문자열" #위조 방지용 비밀키 값
# 참고 키 값 자동생성 : 터미널 창에서 -> python -c "import secrets; print(secrets.token_hex(32))"
# sample : (예시 키 값은 글에서 지움)

app.permanent_session_lifetime = timedelta(seconds=5) #세션만료 시간 5초로 설정

# ... (중간 생략)

@app.route("/setos")
def setos():
    favorite_os = request.args.get("favorite_os") # 사용자가 선택한 운영체제 

    if favorite_os:
        session.permanent = True #세션 만료 시간 설정
        session["f_os"]=favorite_os # "f_os" 키로 특정값 세션에 저장
        return redirect(url_for("showos"))
    
    else: 
        return render_template("setos.html")

@app.route("/showos")
def showos():
    context = {}

    if "f_os" in session:
        context["f_os"] = session["f_os"]
        context["message"] = f"당신이 선택한 운영체제는 '{session['f_os']}'"
    else:
        context['f_os'] =None
        context["message"] = "운영체제를 선택하지 않았거나 세션이 만료됨"

    return render_template("showos.html", context=context)
```
> 📍 줄 위치: fpro8session/app.py `secret_key` 12행 / `permanent_session_lifetime` 16행 / `setos` 22~32행 / `session.permanent = True` 27행 / `session["f_os"]` 28행 / `showos` 34~45행 / `"f_os" in session` 38행

### 🔧 세션에 필요한 설정들, 각각 무슨 역할?

| 코드 | 역할 |
|---|---|
| `app.secret_key = "임의의_긴_문자열"` | 세션 값이 **위조되지 않게 서명**하는 비밀 키. 주석에도 "위조 방지용 비밀키"라고 적혀 있고, 이게 없으면 `session`을 쓸 수 없음 |
| `permanent_session_lifetime = timedelta(seconds=5)` | 세션이 살아 있는 시간. 실습 확인을 위해 **5초**로 설정 |
| `session.permanent = True` | 이 세션에 위의 만료 시간을 **적용**하겠다는 표시 |
| `session["f_os"] = favorite_os` | 세션에 `dict`처럼 값을 저장 |
| `"f_os" in session` | 세션에 그 키가 있는지 확인 (만료되면 없음) |

`/setos?favorite_os=macos`로 들어가면 값이 세션에 저장되고 `/showos`로 이동해서 `당신이 선택한 운영체제는 'macos'`가 보여요. **6초 뒤에 `/showos`를 다시 요청**했더니 `운영체제를 선택하지 않았거나 세션이 만료됨`으로 바뀌었습니다. 5초 만료를 눈으로 확인한 셈이에요.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **Flask의 기본 세션은 서버에 저장되지 않는다.** 2행 주석에는 "사용자 정보를 서버에 저장하는 기능"이라고 적혀 있는데, Flask 기본 `session`은 **내용을 `secret_key`로 서명해서 쿠키 안에 넣어** 브라우저로 보내요. 다음 fpro9의 세션 쿠키를 꺼내서 앞부분을 base64로 풀어 보니 `{"_permanent":true,"cart":{"물티슈":{"price":5000,"qty":2}}}`가 **그대로 읽혔습니다.** 서명이 있어서 **바꾸면 들통나지만, 읽는 건 막지 못해요.** 그래서 비밀번호처럼 숨겨야 할 값은 세션에도 넣으면 안 됩니다.
- **secret key가 코드 안에 글자 그대로 있다.** fpro8(12행)과 fpro9(6행) 모두 짧은 문자열이 `app.secret_key`에 직접 적혀 있어요. 13행 주석에 `python -c "import secrets; print(secrets.token_hex(32))"`로 키를 만드는 방법이 적혀 있는데, 그 방법으로 만든 값도 **코드에 쓰지 말고 환경 변수에서 읽는 것**이 맞습니다. (그래서 이 글의 코드 블록에서는 값을 바꿔 적었어요. WEEK 11의 DB 설정이 `os.getenv`로 환경 변수를 읽는 것과 이어집니다.)
- **"5초"는 저장한 뒤 5초가 아니라 마지막 요청 후 5초다.** 값을 저장하고 3초 뒤에 `/showos`를 한 번 요청했더니, 그 3초 뒤(저장 후 6초)에도 값이 살아 있었어요. 반대로 요청을 **한 번도 안 하고** 6초를 기다렸더니 사라졌습니다. 요청이 올 때마다 만료 시간이 다시 늘어나는 방식(Flask 기본 설정)이라, "5초 후 새로고침하면 사라진 것을 확인"(showos.html의 안내문)하려면 **새로고침을 5초 뒤에 처음** 해야 해요. 연속으로 누르면 계속 살아 있습니다.

**🐸 느낀 점**: "세션은 서버에 저장되는 거라 안전하다"고 막연히 생각했는데, 직접 풀어 보니 **Flask에서는 쿠키 안에 읽을 수 있는 형태로 들어 있었어요.** 이름이 같아도 구현에 따라 다르다는 게 흥미로웠고, 서버 쪽에 저장하는 방식은 다른 도구가 따로 있다는 점도 다음에 알아보고 싶어졌습니다.

---

## 06. 미니 프로젝트 — 세션으로 만든 장바구니

배운 것을 모아서 **상품 목록 → 장바구니 담기 → 부분 삭제 / 비우기**가 되는 장바구니를 만들었어요. 장바구니 내용은 **세션에 `dict`로** 저장합니다.

> 📂 **fpro9cart/app.py** — 원본 6~7행, 20~69행 (상품 목록 `products`는 생략)

```python
app.secret_key = "임의의_긴_문자열"
app.permanent_session_lifetime = timedelta(minutes=5) #세션 만료 시간 5분

# ... (중간 생략)

@app.route("/cart")
def show_cart():  #cart 목록 보기
    cart = session.get("cart",{})
    total = sum(info["price"] * info["qty"] for info in cart.values()) #금액 = 단가 * 수량 
    return render_template("cart.html", cart=cart, total=total)


@app.route("/add/<int:product_id>")
def add_to_cart(product_id):
    #print("product_id", product_id)

    #세션 cart가 없으면 빈 dict 생성 
    cart = session.get("cart",{})

    #next(..., None) : 묶음형 자료에서 다음 값1개를 꺼내는 함수
    #주문 상품이 product에 기억됨 
    product = next((p for p in products if p["id"] == product_id), None)

    if product is None:
        return "주문 상품을 찾을 수 없습니다.", 404

    #주문 상품이 상품목록에 있으면 장바구니에 추가 
    item_name = product["name"]

    if item_name in cart:
        cart[item_name]["qty"] +=1 #카트에 동일 상품이 있는 경우는 수량만 증가 
    else:
        cart[item_name] = {"price" : product["price"],"qty":1}
        # 카트에 최초 상품일 경우는 수량 1 (qty 요소(key)생성)

    session["cart"] = cart #변수 cart를 세션 "cart" 키에 값으로 저장
    session.permanent = True #5분 만료 적용

    return redirect(url_for("show_cart")) #cart에 저장 후 장바구니(cart 목록) 보기로 이동 

#장바구니 부분 삭제 
@app.route("/remove/<item_name>")
def remove_to_cart(item_name):
    cart = session.get("cart") #세션에서 "cart" key값 모두 읽어 변수에 저장

    if item_name in cart:
        del cart[item_name] #변수 cart 목록에서 부분삭제 상품명을 지움

    session["cart"] = cart # 부분 삭제된 변수 cart를 다시 세션에 "cart" key에 덮어쓰기
    return redirect(url_for("show_cart"))
#장바구니 비우기
@app.route("/clear")
def clear_cart():
    session.pop("cart", None) #세션의 여러개 키 중에서 "cart"라는 키를 추출 
    return redirect(url_for("show_cart"))
```
> 📍 줄 위치: fpro9cart/app.py `secret_key` 6행 / `permanent_session_lifetime` 7행 / `show_cart` 20~24행 / 합계 계산 23행 / `add_to_cart` 27~53행 / `next(...)` 36행 / 수량 증가 45행 / `session["cart"]` 저장 50행 / `permanent` 51행 / `remove_to_cart` 56~64행 / `session.get("cart")` 58행 / `in cart` 60행 / `clear_cart` 66~69행

> 📂 **fpro9cart/templates/cart.html** — 원본 6~27행

```html
{% if cart %}
    <table border="1">
        <tr>
            <th>상품명</th><th>가격</th><th>수량</th><th>합계</th><th>삭제</th>
        </tr>
        {% for name,info in cart.items() %}
            {% set subtotal = info.price * info.qty %}
            <tr>
                <td>{{name}}</td>
                <td>{{info.price}}</td>
                <td>{{info.qty}}</td>
                <td>{{info.subtotal}}</td>
                <td><a href="/remove/{{name}}">주문 부분 삭제</a></td>
            </tr>

        {% endfor %}
    </table>
    <p>총 금액 : {{total}}원</p>
    <a href="/clear">모든 주문 삭제(장바구니 비우기)</a>
{% else %}
    <p>장바구니 비었~다</p>
{% endif %}
```
> 📍 줄 위치: cart.html `if cart` 6행 / `for name,info in cart.items()` 11행 / `set subtotal` 12행 / `info.subtotal` 17행 / 삭제 링크 18행 / `총 금액` 23행

| 단계 | 코드 | 역할 |
|---|---|---|
| 1 | `session.get("cart", {})` | 세션에 장바구니가 없으면 **빈 dict**로 시작 |
| 2 | `next((p for p in products if p["id"] == product_id), None)` | 상품 목록에서 **조건에 맞는 첫 상품**을 찾고, 없으면 `None` |
| 3 | `cart[item_name]["qty"] += 1` | 이미 담긴 상품이면 수량만 +1, 아니면 `{"price": ..., "qty": 1}` 새로 생성 |
| 4 | `session["cart"] = cart` | 바꾼 dict를 세션에 **다시 저장** |
| 5 | `sum(info["price"] * info["qty"] for info in cart.values())` | 합계 금액 |

`물티슈`를 두 번 담고 `/cart`를 보면 수량 2, **총 금액 10000원**이 나왔어요. 없는 상품(`/add/99`)은 404를 돌려줬습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **"합계" 칸이 비어 있다.** cart.html 12행에서 `{% set subtotal = info.price * info.qty %}`로 값을 만들어 놓고, 17행은 `{{info.subtotal}}`을 출력해요. `info`(장바구니 항목)에는 `subtotal`이라는 키가 없어서 **아무것도 출력되지 않았습니다.** 실제로 표의 합계 칸이 비어 있었고, 총 금액(하단)만 맞게 나왔어요. 17행을 `{{subtotal}}`로 바꾸면 됩니다.
- **장바구니 없이 `/remove/...`를 부르면 500 오류.** 58행 `session.get("cart")`는 기본값이 없어서 세션이 없거나 **5분이 지나 만료**되면 `None`이에요. 그러면 60행 `item_name in cart`가 `TypeError: argument of type 'NoneType' is not iterable`로 터졌습니다. 같은 파일의 `show_cart`는 `session.get("cart", {})`로 기본값을 줬는데, `remove`에서만 빠졌어요.
- **상태를 바꾸는 요청을 GET 링크로 보낸다.** 담기(`/add/<id>`), 삭제(`/remove/...`), 비우기(`/clear`) 모두 링크(GET)예요. GET은 "조회"용이라서 미리보기나 자동 새로고침 때 **의도치 않게 실행**될 수 있습니다. WEEK 11 `fpro10db`의 삭제가 POST 폼이었던 것과 비교됐어요.
- **금액을 서버에서 다시 계산하지 않고 세션 값을 믿는다.** 23행의 합계는 세션에 들어 있던 `price`를 그대로 곱해요. 가격이 세션에 서명돼 있어서 마음대로 못 바꾸지만, 상품 가격이 바뀐 뒤에도 **담을 때의 가격**이 남아요. 이 장바구니는 연습용이라 괜찮지만, 실제 결제라면 서버의 상품 목록에서 다시 읽어야 합니다.

**🐸 느낀 점**: 세션에 `dict`를 넣고 꺼내는 건 쉬웠는데, **"세션에 다시 저장하는 걸 잊으면 바뀐 내용이 안 남는다"** 는 부분을 주석으로 직접 적어 두셔서(`session["cart"] = cart`) 확실히 기억에 남았어요. 그리고 `get`에 기본값을 주느냐 마느냐 하나로 오류가 갈린다는 게 작은 습관의 차이로 보였습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| `@app.route`와 URL 변수로 Flask 서버를 만들 수 있다 | 🟢 |
| `app.run` 개발 서버와 `waitress` 실무 서버의 차이를 설명할 수 있다 | 🟡 |
| `render_template`으로 값을 넘기고 `templates` / `static` 폴더 역할을 설명할 수 있다 | 🟢 |
| 템플릿 상속(`extends`, `block`)과 `if` / `for` / filter를 쓸 수 있다 | 🟢 |
| GET(`request.args`)과 POST(`request.form`)를 구분해서 쓸 수 있다 | 🟢 |
| 서버 쪽 입력 검사가 왜 필요한지 설명할 수 있다 | 🟡 |
| 쿠키 옵션(`httponly`, `samesite`, `max_age`)을 설명할 수 있다 | 🟡 |
| `secret_key`와 `session`이 어떻게 동작하는지 설명할 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

AI 모델이 만든 결과를 현장의 사람이 보려면, 결국 **웹 화면(서버)** 이 필요해요. 이번 주에 만든 "주소 하나에 함수 하나" 구조가 그 가장 작은 모양이었습니다. 탐지 결과를 보여 주는 화면이든 모델을 호출하는 화면이든, 요청을 받아 처리해서 돌려주는 흐름은 같다고 느꼈어요.

또 하나는 **누가 요청했는지 기억하는 일**이에요. 쿠키와 세션으로 "이 사람은 로그인했다"를 유지하는 방식이 운영 화면의 접근 관리의 출발점이고, 이번 주에 확인했듯이 **세션도 내용이 읽힐 수 있다**는 걸 알면 어떤 값을 넣고 뺄지 조심하게 돼요. 마지막으로 이번 주에 반복해서 나온 **"입력값을 그대로 믿지 않는다"** (HTML에 그대로 출력된 값, 브라우저에서만 한 검사, 코드에 박힌 비밀 키)는 보안이 중요한 방산 분야에서 특히 기본기가 될 것 같습니다.

## NEXT

다음 WEEK 11에서는 Flask 학습의 뒤쪽 절반을 정리해 보겠습니다. 🐸
