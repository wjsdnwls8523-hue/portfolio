> ⚠️ **이 문서의 `📂` `📍` 표시와 아래 메모·폴더 지도는 정리용 참고입니다. 네이버 블로그에 올릴 때는 지우세요.**
> - `📂`은 "이 코드가 어느 폴더의 어느 파일 것인지", `📍`은 "그 파일의 몇 행인지"를 적은 **개인용 태그**예요.
> - 코드 블록이 원본 그대로인지, 정리해서 줄인 것인지도 `📂` 줄에 적어 뒀어요.
> - web2.html 26행에 실제 이메일 주소가 있어서, 이 글의 코드에서는 `example@naver.com`으로 바꿨어요. 이미지 URL도 줄였습니다.
> - header.jpg, soccer.jpg는 실제 선수와 협회 홍보물이라, 블로그에 올리실 땐 저작권과 초상권을 확인하세요. 글에서는 이미지 내용을 직접 쓰지 않았어요.
> - "오늘의 삽질"은 직접 겪은 일이 아니라 **코드를 다시 읽거나 실행해 보고 발견한 것**을 적었어요. 겪은 일과 다르면 고쳐 쓰세요.
> - `.env`(DB 접속 정보)는 열어 보지 않았고, 글에도 값은 쓰지 않았어요. 올릴 때도 `.env`는 절대 같이 올리지 마세요.

> 📂 **내 폴더 지도** (이 글에 나오는 파일이 실제로 어디 있는지)
>
> ```
> C:\works\projects\
> ├─ pro6web2\                  ← 웹 서버 · CGI 실습 (서버를 이 폴더에서 실행)
> │   ├─ httpserver1.py          (정적 서버)        ※위치 추정
> │   ├─ httpserver2.py          (CGI 서버)
> │   ├─ index.html · friend.html
> │   ├─ abc.html · def.html                       ※위치 추정
> │   ├─ cgi-bin\  hello.py · world.py · my.py · friend.py · sangpum.py · .env
> │   └─ images\   image.jpg
> ├─ pro7quiz\                  ← 미니 레이아웃 ※위치 추정
> │   ├─ main.html · home.html · menu1.html · menu2.html · test.css
> │   └─ imagess\  header.jpg · soccer.jpg
> └─ pro7web3basic\             ← HTML · CSS 기초
>     ├─ web1.html · web2.html · web3.html · web4css.html
>     ├─ sample.txt · sample.dat
>     ├─ css\    pro7.css
>     ├─ image\  food.jpg
>     ├─ js\     (비어 있음)
>     ├─ kbs\sbs\  aa.html
>     └─ mbc\    bb.html
> ```
>
> ※위치 추정: 연결된 폴더 밖에 있어서 제가 직접 열어 보진 못했고, 파일 안의 상대 경로(`../index.html`, `imagess/header.jpg`, `css/pro7.css` 등)로 짐작한 거예요. 실제와 다르면 알려 주세요.

> 📂 **파일 → 글의 어느 부분 → 한 줄 역할** (나만 보는 색인)
>
> | 글의 부분 | 파일 | 한 줄 역할 |
> |---|---|---|
> | 01 | `pro6web2/httpserver1.py` | 정적 웹 서버를 띄우는 **실행 파일** |
> | 01 | `abc.html`, `def.html` | 서버가 그대로 보내 줄 **샘플 문서** (링크, `history.back()`) |
> | 02 | `pro6web2/httpserver2.py` | CGI를 실행할 수 있는 웹 서버 **실행 파일** (`cgi_directories` 설정) |
> | 02 | `cgi-bin/hello.py` | 가장 단순한 CGI (`print()`로 header + HTML 출력) |
> | 02 | `cgi-bin/world.py` | 변수를 `.format()`으로 HTML에 끼워 넣는 CGI (글에는 코드를 안 실음) |
> | 03 | `pro6web2/index.html` | 메인 화면. `my.py?name=...` 링크가 있음 |
> | 03 | `cgi-bin/my.py` | **GET** 값 받기 (`QUERY_STRING`) |
> | 03 | `pro6web2/friend.html` | **POST** form (action이 `cgi-bin/friend.py`) |
> | 03 | `cgi-bin/friend.py` | GET/POST를 구분해서 값 받기 |
> | 04 | `cgi-bin/sangpum.py` + `cgi-bin/.env` | MariaDB `sangdata` 테이블을 읽어 HTML 표로 출력 / DB 접속 정보 보관 |
> | 05 | `pro7web3basic/web1.html` | block·inline, 엔티티, 목록, `pre` |
> | 06 | `pro7web3basic/web2.html` | 이미지, 링크, 경로, `iframe` |
> | 06 | `kbs/sbs/aa.html`, `mbc/bb.html` | 폴더를 나눠서 상대·절대 경로를 연습한 문서 |
> | 06 | `sample.txt`, `sample.dat` | 링크를 눌렀을 때 "보이는 파일 / 다운로드되는 파일" 비교용 |
> | 07 | `pro7web3basic/web3.html` | `table`(병합), `form` 입력 요소 |
> | 08 | `pro7web3basic/web4css.html` | CSS 3가지 방식(inline / internal / external) 비교 |
> | 08 | `pro7web3basic/css/pro7.css` | web4css.html이 `<link>`로 가져다 쓰는 **external CSS** |
> | 09 | `pro7quiz/main.html` | 미니 레이아웃의 **틀** (nav + iframe + footer) |
> | 09 | `home.html`, `menu1.html`, `menu2.html` | iframe 안에 뜨는 **본문 페이지들** |
> | 09 | `pro7quiz/test.css` | main.html의 모양(float, 폭) |

---

# WEEK 08 — Web 기초: 웹 서버, CGI, HTML, CSS로 첫 웹페이지 만들기

안녕하세요, 개구리연구소장 피터입니다 🐸

지난주엔 Socket으로 서버와 client가 직접 대화하게 만들었죠. 이번 주는 그 위에 올라가는 **Web**을 배웠습니다. 웹 서버를 Python으로 띄워 보고, 브라우저가 받아 보는 HTML을 직접 쓰고, CSS로 꾸미는 것까지요. 그리고 WEEK 06에서 만든 MariaDB 연동 코드가 웹페이지 안으로 들어오는 순간이 있었는데, 그게 이번 주 제일 재밌었습니다 ㅋㅋㅋ

## 이번 주에 다룬 것들

- `HTTPServer` + `SimpleHTTPRequestHandler`로 정적 웹 서버 띄우기
- `CGIHTTPRequestHandler`로 Python 스크립트를 웹에서 실행하기 (CGI)
- CGI에서 HTTP header와 body를 `print()`로 직접 출력하기
- GET 방식(`QUERY_STRING`)과 POST 방식(`stdin`, `CONTENT_LENGTH`)으로 값 받기
- 웹페이지에서 MariaDB 데이터를 읽어 표로 출력하기
- HTML 기본 tag: block vs inline, 목록, 엔티티(`&nbsp;`, `&lt;`), `pre`
- `img`, `a`, `iframe`과 상대 경로 / 절대 경로
- `table`(`colspan`, `rowspan`)과 `form`(text, password, radio, checkbox, select, file, hidden ...)
- CSS 적용 3가지 방식: inline, internal, external
- Selector: tag, class, id, 동적(`:focus`, `:hover`), 자손(`div b`)과 직계 자식(`div > b`)
- `float`, `iframe target`, Bootstrap으로 프레임 레이아웃 만들기

---

## 01. 웹 서버를 Python 몇 줄로 띄우기

Web server는 client(웹 브라우저)의 요청을 받아서 HTML 문서, 이미지, CSS, JavaScript 같은 **정적 콘텐츠**를 HTTP로 돌려주는 프로그램입니다. 이걸 Python 표준 라이브러리로 직접 만들어 봤어요.

> 📂 **pro6web2 / httpserver1.py** — 원본 8~19행 그대로 (주석만 일부 정리)

```python
from http.server import SimpleHTTPRequestHandler, HTTPServer

port = 7777

# GET 요청에 대해 문서를 읽어 client로 전송하는 역할
handler = SimpleHTTPRequestHandler

# HTTPServer 객체 생성 - 서버 소켓 생성, 바인딩, listen() 수행
serv = HTTPServer(('192.168.0.35', port), handler)  # 127.0.0.1
print('웹 서비스 시작 ...')

serv.serve_forever()  # client 요청 대기 - 무한 루프
```
> 📍 줄 위치: 8~19행 (전체) / port 10행 / handler 13행 / HTTPServer 16행 / serve_forever 19행

서버를 실행한 폴더의 `abc.html`, `def.html` 같은 파일을 브라우저가 `http://서버주소:7777/abc.html`로 요청하면 그대로 보내 줍니다.

> 📂 **abc.html** (위 3줄: 링크) + **def.html** (맨 아래 `history.back()` 버튼) — 두 파일에서 골라 합쳐서 줄인 것

```html
<h1>환영합니다</h1>
<a href="http://www.naver.com">가자 네이버로</a>
<a href="def.html">def문서</a>보여줘
...
<input type="button" value="이전으로" onclick="history.back()"/>
```
> 📍 줄 위치: abc.html 9~14행 (링크) / def.html 11행 (`history.back()` 버튼)

### 🔧 이 코드는 줄마다 무슨 역할?

| 코드 | 역할 |
|---|---|
| `port = 7777` | 서버가 문을 열어 둘 **번호**. 브라우저에서는 주소 뒤에 `:7777`을 붙여서 접속해요 |
| `handler = SimpleHTTPRequestHandler` | "요청이 오면 **어떻게 처리할지**" 담당. 여기서는 GET 요청이 오면 서버 폴더에서 파일을 찾아 보내 줘요 |
| `HTTPServer((ip, port), handler)` | **서버 본체.** 주소와 번호, 그리고 처리 담당(handler)을 묶어서 서버를 만들어요 |
| `'192.168.0.35'` | 서버가 **받아들일 주소.** 내 PC에 실제로 배정된 주소여야 하고, 같은 네트워크의 다른 PC에서도 접속할 수 있어요. 주석의 `127.0.0.1`은 "내 컴퓨터 안에서만" 접속되는 주소예요 |
| `serve_forever()` | 요청이 올 때까지 **무한 대기**. 서버는 이 줄에서 멈춰 있고, 요청이 오면 handler가 처리해요 |
| 서버를 실행한 폴더 | 그 폴더가 웹의 맨 위(`/`)가 돼요. 그래서 `abc.html`이 이 폴더에 있어야 `/abc.html`로 열려요 |

WEEK 07에서 직접 짰던 socket 서버와 비교하면 이렇게 됩니다.

| 구분 | WEEK 07 socket 서버 | 이번 `HTTPServer` |
|---|---|---|
| 서버 만들기 | `socket()` → `bind()` → `listen()` → `accept()`를 직접 호출 | `HTTPServer((ip, port), handler)` 한 줄이 socket 생성, bind, listen을 대신 수행 |
| 요청 처리 | `recv()`로 받은 bytes를 내가 해석 | handler가 GET 요청을 해석해서 파일을 찾아 전송 |
| 응답 | `send()`로 bytes를 직접 전송 | 파일 내용을 HTTP response로 만들어 전송 |
| client | 내가 짠 socket client | 웹 브라우저 |

**🐸 느낀 점**: 코드 주석에 "서버 소켓 생성, 바인딩, listen() 수행"이라고 적혀 있는 걸 보고, WEEK 07에서 손으로 하나씩 하던 일이 이 한 줄 안에 다 들어 있다는 걸 알았어요. 지난주에 바닥을 먼저 만져 봐서, 이번 주에 "라이브러리가 대신 해 주는 일"이 뭔지 눈에 보였습니다.

---

## 02. CGI — 웹페이지가 Python을 실행하게 하기

정적 웹 서버는 파일을 그대로 줄 뿐이에요. 그런데 `CGIHTTPRequestHandler`를 쓰면 `/cgi-bin` 아래의 **Python 프로그램을 실행하고 그 출력 결과를 브라우저로 보내 줍니다.** CGI(Common Gateway Interface)는 웹 서버와 외부 프로그램 사이에서 정보를 주고받는 규약이라고 배웠어요.

> 📂 **pro6web2 / httpserver2.py** — 원본 10~27행 그대로

```python
from http.server import CGIHTTPRequestHandler, HTTPServer

PORT = 2356

class Handler(CGIHTTPRequestHandler):
    cgi_directories = ['/cgi-bin']  # CGI 스크립트가 위치한 디렉토리 지정

def runFunc():
    serv = HTTPServer(('127.0.0.1', PORT), Handler)
    print('웹 서비스 진행 중 ...')
    try:
        serv.serve_forever()
    except Exception as e:
        print('웹 서비스 종료 ...')
    finally:
        serv.server_close()  # 서버 종료

if __name__ == '__main__':
    runFunc()
```
> 📍 줄 위치: 10행 (PORT) / 12~13행 (Handler 클래스) / 15~24행 (runFunc) / 26~27행 (실행부)

### 🔧 서버 설정, 각 줄은 무슨 역할?

| 코드 | 역할 |
|---|---|
| `class Handler(CGIHTTPRequestHandler)` | CGI를 처리할 수 있는 handler를 **상속**받아서, 거기에 내 설정을 얹은 것 |
| `cgi_directories = ['/cgi-bin']` | **CGI 설정값.** "이 폴더 안의 `.py`는 **실행**해서 결과를 보내라"는 뜻이에요. 목록 밖의 파일은 실행하지 않고 **파일 그대로** 전송해요 |
| `runFunc()` | 서버 켜는 일을 함수 하나로 묶은 것 |
| `try` / `except` | `serve_forever()`로 대기하다가 Ctrl+C 같은 예외가 나면 종료 메시지 출력 |
| `finally: serv.server_close()` | 어떻게 끝나든 서버 socket을 **반납** (WEEK 07의 `conn.close()`와 같은 뒷정리) |
| `if __name__ == '__main__'` | 이 파일을 **직접 실행했을 때만** 서버를 켜기. 다른 파일이 import하면 서버가 안 켜져요 |

`cgi_directories`가 실제로 어떻게 갈리는지 간단한 서버를 만들어 확인해 봤습니다.

| 요청 | 파일 위치 | 결과 |
|---|---|---|
| `/cgi-bin/ok.py` | `cgi-bin` 안 | Python이 **실행**되고, `print()`한 결과가 나옴 |
| `/outside.py` | `cgi-bin` 밖 | 실행되지 않고 **소스 코드가 그대로** 보임 |

CGI 스크립트는 **`print()`로 출력한 내용이 그대로 브라우저로 갑니다.** 그래서 HTTP header를 먼저 출력하고, 빈 줄을 하나 넣은 뒤, HTML body를 출력하는 순서예요.

> 📂 **pro6web2 / cgi-bin / hello.py** — 원본 1~24행을 줄여서 정리 (주석·`<head>` 부분 생략, header 철자는 `Content-Type`으로 바로잡음. 원본은 `Context-Type`)

```python
# cgi-bin/hello.py
import sys
sys.stdout.reconfigure(encoding='utf-8')  # 한글 깨짐 방지

ss = "파이썬 자료 출력"
ss2 = 123 + 200

print("Content-Type:text/html; charset=utf-8")  # 1) header
print()                                          # 2) 빈 줄 = header의 끝
print("<!DOCTYPE html>")                         # 3) body
print("<h2>파이썬 문서의 자료 출력</h2>")
print(f"파이썬 변수 값1 : {ss}<br/>")
print(f"파이썬 변수 값2 : {ss2}<br/>")
```
> 📍 줄 위치: 2~3행 (reconfigure) / 5, 8행 (변수) / 11행 (header) / 12행 (빈 줄) / 13~24행 (HTML 출력)

| hello.py의 코드 | 역할 |
|---|---|
| `sys.stdout.reconfigure(encoding='utf-8')` | `print()`의 출력 글자를 **UTF-8로 고정.** 아래 header의 `charset=utf-8`과 짝을 맞춰서 한글이 깨지지 않게 해요 |
| `print("Content-Type:text/html; charset=utf-8")` | **HTTP header.** "지금부터 보내는 건 HTML이고 UTF-8이야"라고 브라우저에 알려 줘요 |
| `print()` (빈 줄) | **header의 끝** 표시. 이 빈 줄 아래부터가 body예요 |
| `print("<h2>...")` 이후 | **body.** 브라우저가 화면에 그릴 HTML |
| `ss`, `ss2` 변수 | Python이 서버에서 **계산해 둔 값.** 이걸 `f-string`으로 HTML 사이에 끼워 넣어요 |

| 구분 | 정적 서버 (`SimpleHTTPRequestHandler`) | CGI 서버 (`CGIHTTPRequestHandler`) |
|---|---|---|
| 하는 일 | 있는 파일을 그대로 전송 | Python 스크립트를 실행해서 그 출력을 전송 |
| 결과 | 항상 같은 문서 | 실행할 때마다 값이 달라질 수 있음 |
| 대표 파일 | `abc.html` | `cgi-bin/hello.py` |
| 쓰는 곳 | HTML, 이미지, CSS | 계산 결과, 입력값 처리, DB 조회 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **서버에서 실행한 `print()`는 콘솔이 아니라 브라우저로 간다.** my.py 20행의 `print(f"서버에서 출력 : ...")`은 서버 콘솔에 찍힐 줄 알고 쓴 것 같은데, 실제로 돌려 보니 이 줄도 응답에 섞여 들어갔어요. header를 출력하기 **전에** 나가서 header 자리에 끼어 버립니다. CGI에서는 모든 `print()`가 곧 응답이에요.
- **header 철자.** hello.py는 `Context-Type`, 나머지 CGI 파일은 `Contet-Type`으로 적혀 있었어요. 정답은 `Content-Type`입니다. 실행해 보니 `Content-Type` header가 응답에 아예 없었는데도 Chromium이 알아서 HTML로 렌더링해 줘서 그냥 돌아가고 있었어요. 철자가 틀려도 티가 안 나서 더 위험한 오타였습니다.
- **`cgi-bin` 밖의 `.py`는 소스가 그대로 보인다.** 위 표처럼 `cgi_directories`에 없는 폴더의 `.py`는 실행되지 않고 파일로 내려가요. 서버 폴더에 DB 접속 코드가 든 `.py`를 아무 데나 두면 그 소스가 브라우저에서 읽힐 수 있다는 뜻이라, 폴더를 나누는 이유가 설정값 하나로 이해됐어요.
- **world.py의 `<img>`.** 23행 `<img src="../images/image.jpg"`에 닫는 `>`가 없어서 다음 줄의 `<br/>`와 엉킬 수 있어요.
- **`CGIHTTPRequestHandler`는 deprecated.** Python 3.13에서 deprecated라고 표시되고 3.15에서 제거될 예정이에요. 수업용으로는 CGI의 원리를 이해하기 좋지만, 실제 서비스는 Flask 같은 framework를 쓴다는 걸 알아 두려고 합니다.

**🐸 느낀 점**: "웹페이지를 만든다"는 게 결국 **문자열을 정해진 순서로 출력하는 일**이라는 걸 CGI에서 처음 느꼈어요. header, 빈 줄, body라는 약속만 지키면 브라우저는 그게 파일인지 프로그램이 만든 건지 신경 쓰지 않더라고요.

---

## 03. 값 전달 — GET과 POST

브라우저가 서버로 값을 보내는 방법은 크게 두 가지를 실습했습니다.

**GET: URL 뒤에 붙여서 보내기 (`my.py`)**

> 📂 **pro6web2 / cgi-bin / my.py** — 원본 12~19행 (앞뒤 주석·출력 부분 생략). 이 값을 보내는 링크는 **pro6web2 / index.html** 12행

```python
import os
import urllib.parse

# URL 뒤에 ?변수=값&변수=값 으로 주면 환경변수 QUERY_STRING에 들어 있음
query = os.environ.get("QUERY_STRING", "")
params = urllib.parse.parse_qs(query)   # dict로 변환

irum = params.get('name', [""])[0]      # 값이 없으면 [""] 사용
nai = params.get("age", [""])[0]
```
> 📍 줄 위치: 12~13행 (QUERY_STRING, parse_qs) / 18~19행 (값 꺼내기)

**POST: form으로 보내기 (`friend.html` + `friend.py`)**

> 📂 **pro6web2 / friend.html** — 원본 10~18행을 줄여서 정리 (입력창 일부만)

```html
<form action="cgi-bin/friend.py" method="post">
    이름: <input type="text" name="name" /><br/>
    전화: <input type="text" name="phone" /><br/>
    <input type="radio" name="gen" value="남" checked>남자
    <input type="radio" name="gen" value="여">여자
    <input type="submit" value="서버로 전송">
</form>
```
> 📍 줄 위치: 10~18행

> 📂 **pro6web2 / cgi-bin / friend.py** — 원본 9~17행 (주석만 정리)

```python
# GET/POST 요청 구분
method = os.environ.get("REQUEST_METHOD", "GET")

if method == "POST":
    length = int(os.environ.get("CONTENT_LENGTH", 0))
    body = sys.stdin.read(length)          # POST는 body로 들어옴
else:  # GET일 때
    body = os.environ.get("QUERY_STRING", "")

params = urllib.parse.parse_qs(body)
```
> 📍 줄 위치: 9행 (REQUEST_METHOD) / 11~15행 (분기) / 17행 (parse_qs)

### 🔧 값은 어떻게 Python까지 오는 걸까?

CGI 서버는 스크립트를 실행하기 직전에, 요청 정보를 **환경변수**에 담아 줍니다. 스크립트는 그걸 `os.environ`으로 꺼내 쓰는 거예요.

| 이름 | 누가 채워 주나 | 담긴 것 | 쓰는 곳 |
|---|---|---|---|
| `REQUEST_METHOD` | 서버 | `GET` 또는 `POST` | friend.py: 어느 쪽 요청인지 구분 |
| `QUERY_STRING` | 서버 | 주소의 `?` 뒤 문자열 (`name=tom&age=23`) | my.py, friend.py(GET일 때) |
| `CONTENT_LENGTH` | 서버 | POST body의 길이 | friend.py: `stdin.read()`로 **몇 글자 읽을지** |
| `stdin` | 서버 | POST body 본문 | friend.py(POST일 때) |

| 코드 | 역할 |
|---|---|
| `os.environ.get("QUERY_STRING", "")` | 환경변수를 꺼내되, **없으면 빈 문자열**을 쓰기. 값 없이 접속해도 에러가 안 나요 |
| `urllib.parse.parse_qs(query)` | `name=tom&age=23` 같은 문자열을 `{'name': ['tom'], 'age': ['23']}` **dict로 변환.** 값이 항상 **list**로 들어와요 (같은 이름이 여러 번 올 수 있어서) |
| `params.get('name', [""])[0]` | list에서 **첫 번째 값**을 꺼내기. 이름이 아예 없으면 기본값 `[""]`를 써서 `[0]`이 에러 나지 않게 해요 |

| 구분 | GET | POST |
|---|---|---|
| 값이 가는 위치 | URL 뒤 (`?name=tom&age=23`) | 요청의 body |
| CGI에서 읽는 곳 | 환경변수 `QUERY_STRING` | `sys.stdin.read(CONTENT_LENGTH)` |
| 주소창에 값이 보이는가 | 보임 | 안 보임 |
| 어울리는 용도 | 조회, 링크로 값 전달 | 로그인, 회원가입 같은 입력 전송 |
| 이번 실습 파일 | `index.html` → `my.py` | `friend.html` → `friend.py` |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

**`?name=tom$age=23`의 `$`.** index.html 12행에 `cgi-bin/my.py?name=tom$age=23`으로 적혀 있는데, 변수 구분자는 `$`가 아니라 **`&`**예요. 실제로 두 주소를 비교해 봤습니다.

| 주소 | 화면에 나온 결과 |
|---|---|
| `?name=tom&age=23` | 이름은 tom, 나이는 23 |
| `?name=tom$age=23` | 이름은 `tom$age=23`, 나이는 (빈 값) |

에러 없이 값만 이상하게 나와서 조용히 틀리는 종류였어요. my.py 15행 주석 예시에도 같은 `$`가 있어서, 아마 처음에 그대로 따라 쓴 것 같아요.

**🐸 느낀 점**: GET은 값이 URL에 그대로 보이고 POST는 body로 숨어서 간다는 차이를, `QUERY_STRING`과 `stdin`이라는 **읽는 위치가 다르다**는 코드로 확인하니 훨씬 선명했어요. 그리고 비밀번호 같은 건 왜 POST로 보내는지도 자연스럽게 이해됐습니다.

---

## 04. 웹페이지에서 MariaDB 읽기 — WEEK 06이 웹으로

WEEK 06에서 만든 연결 코드를 CGI 안에 넣으면, 웹페이지가 DB의 데이터를 보여 줍니다. 연결 정보는 그때처럼 `.env`에서 읽어 오고요.

> 📂 **pro6web2 / cgi-bin / sangpum.py** — 원본을 정리해서 줄인 것 (`sys.stdout.reconfigure`, header 출력, `try/except/finally`는 생략하고 `</tr>`는 닫음). 접속 정보는 같은 폴더의 **cgi-bin / .env**에 있음 (값은 열어 보지 않음)

```python
# cgi-bin/sangpum.py
import MySQLdb
from dotenv import load_dotenv
import os

load_dotenv()
config = {
    'host': os.getenv('DB_HOST'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME'),
    'port': int(os.getenv('DB_PORT')),
    'charset': os.getenv('DB_CHARSET')
}

conn = MySQLdb.connect(**config)
cursor = conn.cursor()
cursor.execute("select code, sang, su, dan from sangdata")

datas = cursor.fetchall()
print("<table border='1'>")
print("<tr><td>코드</td><td>품명</td><td>수량</td><td>단가</td></tr>")
for data in datas:
    print("<tr>")
    print(f"<td>{data[0]}</td>")
    print(f"<td>{data[1]}</td>")
    print(f"<td>{data[2]}</td>")
    print(f"<td>{data[3]}</td>")
    print("</tr>")
print("</table>")
```
> 📍 줄 위치: 7~11행 (import, dotenv) / 13~20행 (config) / 37~38행 (connect) / 39~41행 (select) / 43행 (fetchall) / 44~53행 (표 출력)

### 🔧 `config`는 무슨 역할일까?

`config`는 **DB에 접속하기 위한 정보를 한곳에 모아 둔 dict**입니다. 접속 정보가 코드 여기저기 흩어져 있지 않고, 이름표(key) 붙은 묶음 하나가 되는 거죠. 이게 `MySQLdb.connect(**config)` 한 줄로 "접속 정보 전부"를 넘기는 재료가 됩니다.

| `config`의 key | `.env`에서 읽는 이름 | 뜻 |
|---|---|---|
| `host` | `DB_HOST` | DB 서버가 있는 **주소** |
| `user` | `DB_USER` | 접속할 **계정** (WEEK 02.5에서 만든 계정) |
| `password` | `DB_PASSWORD` | 그 계정의 **비밀번호** |
| `database` | `DB_NAME` | 쓸 **DB 이름** (`use`로 고르는 그것) |
| `port` | `DB_PORT` | DB가 문 열어 둔 **포트 번호** |
| `charset` | `DB_CHARSET` | 한글이 깨지지 않게 맞추는 **문자 인코딩** |

이 정보가 코드 안으로 들어오는 과정은 이 순서예요.

| 순서 | 코드 | 하는 일 |
|---|---|---|
| 1 | `.env` 파일 | 접속 정보를 **코드 밖**에 `DB_HOST=...` 형태로 보관 |
| 2 | `load_dotenv()` | `.env`를 읽어서 **환경변수**로 올려 줌 |
| 3 | `os.getenv('DB_HOST')` | 환경변수에서 값을 **하나씩 꺼냄** (항상 **문자열**, 없으면 `None`) |
| 4 | `config = {...}` | 꺼낸 값을 **dict 하나로 묶음** |
| 5 | `MySQLdb.connect(**config)` | `**`로 dict를 풀어서 `connect(host=..., user=..., ...)`처럼 **키워드 인자로 전달** |

여기서 짚어 둘 것들입니다.

- **왜 `int()`가 있을까?** `os.getenv`는 항상 문자열을 돌려주는데 port는 숫자여야 해서, `port`만 `int(...)`로 바꿔 줘요.
- **왜 `.env`로 분리할까?** 비밀번호를 코드에 직접 쓰면 코드를 공유하는 순간 같이 나가요. 코드는 올리고 `.env`만 빼면 되고, 집과 학원처럼 DB 환경이 바뀌어도 `.env`만 고치면 됩니다. 이 글에서도 값은 하나도 적지 않았어요.
- **`.env`는 어디서 찾을까?** `sangpum.py`와 **같은 폴더**(`cgi-bin`)에 두면 돼요. 다른 폴더에서 스크립트를 실행해도 스크립트 옆의 `.env`를 찾는 걸 확인했습니다.
- **WEEK 06과의 차이.** 그때는 `dbconnect.json`을 `json`으로 읽거나 `.env`를 썼는데, 둘 다 "접속 정보를 코드 밖에 둔다"는 같은 목적이었어요.

나머지 DB 관련 코드도 정리해 두면 이렇습니다.

| 코드 | 역할 |
|---|---|
| `conn = MySQLdb.connect(**config)` | DB와 **연결(통로)을 만듦** |
| `cursor = conn.cursor()` | SQL을 **실행하고 결과를 받아 오는 도구** |
| `cursor.execute("select ...")` | SQL을 DB로 보냄 |
| `cursor.fetchall()` | 결과 **모든 행**을 가져옴. 행마다 tuple이라 `data[0]`처럼 번호로 꺼내요 |
| `finally: conn.close()` | 성공하든 실패하든 **연결을 닫음** |
| `print("<table>...")` | 결과를 **HTML로 만들어 브라우저로 보냄** (이게 CGI의 출력) |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`int(os.getenv('DB_PORT'))`는 `try` 밖에 있다.** `.env`를 못 찾거나 `DB_PORT` 줄이 없으면 `os.getenv`가 `None`을 주고, `int(None)`은 `TypeError`가 납니다 (직접 돌려서 확인). 이 줄은 `try`보다 위(18행)라서 `except`로 잡히지도 않고, 화면에는 아무것도 안 뜰 거예요.
- **`</tr>`가 없다.** 원본은 45행 header 줄 끝에 `<td>`가 하나 더 붙어 있고, 행마다 `</tr>`도 빠져 있어요. 브라우저가 알아서 고쳐서 보여 주지만, 위 코드는 닫아서 정리했습니다.
- **`print("오류 :" + e)`** (56행)는 문자열에 예외 객체를 더하는 거라 오류가 나는 순간 또 `TypeError`가 납니다. `str(e)`로 바꿔야 해요.

**🐸 느낀 점**: `cursor.fetchall()`로 받은 tuple을 `for`로 돌면서 `<td>`로 감싸 출력하는 게, WEEK 06에서 콘솔에 `print`하던 것과 **출력 대상만 바뀐 같은 코드**더라고요. 지금까지 따로 배운 Python, SQL, HTML이 한 파일에서 만나서 "아, 이게 웹 서비스의 가장 작은 모양이구나" 싶었습니다.

---

## 05. HTML 기본 — 브라우저는 HTML parser

이제 CGI가 출력하던 HTML 자체를 제대로 배웠습니다. Tag는 문서의 구조와 형태를 표현하는 명령어고, `<>` 안에 키워드를 적어요. 그리고 **출력 방식에 따라 두 종류**로 나뉩니다.

| 구분 | Block 방식 | Inline 방식 |
|---|---|---|
| 줄바꿈 | 행 분리가 자동으로 이루어짐 | 같은 행에 계속 출력 |
| 대표 tag | `p`, `h1~h6`, `div`, `ol`, `li`, `section` | `b`, `i`, `span` |
| 영역 설정 | `div`, `section`은 행 전체 | `span`은 일부 영역만 |

> 📂 **pro7web3basic / web1.html** — 9~39행쯤에서 골라 줄여서 합친 것 (원본은 이 순서대로 쭉 이어져 있지 않음)

```html
<p><b>문단</b> <strong>나누기</strong></p>
<h1>표제용 문로 가장 큼</h1>
<h6>표제용 문로 가장 작은</h6>
<div style="background-color: yellow;">구역 설정 태그(행 전체)</div>
<section style="background-color: yellow;">시맨틱 태그</section>
<span style="background-color: silver;">구역 설정 태그(일부 영역만)</span>
<hr size="10" width="200" color="blue">

<pre>
내가 입력한
    그대로  <b>결  과</b>  가
보임
</pre>

<ul><li>파이썬</li><li>접착제 언어</li></ul>   <!-- 순서 없는 목록 -->
<ol><li>MariaDB</li><li>관계형데이터베이스</li></ol> <!-- 순서 있는 목록 -->
```
> 📍 줄 위치: 엔티티 11행 / block·inline 설명 14~15행 / `p` 18행 / `h1`·`h6` 21~22행 / `div`·`section`·`span` 23~25행 / `hr` 26행 / `pre` 27행~ / `ul` 35행 / `ol` 39행

그리고 화면에 `<`, `>`, 공백을 그대로 보여 주려면 **엔티티**를 써야 했어요.

| 쓰고 싶은 것 | 엔티티 |
|---|---|
| 공백 여러 개 | `&nbsp;` |
| `<` | `&lt;` |
| `>` | `&gt;` |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

web1.html은 끝이 `</html>`로 닫히는데 그 앞에 **`</body>`가 없어요** (43행). 또 9행처럼 "Tag: ... `<>`안에 키워드를 적음"을 본문에 그냥 쓰면 브라우저가 `<>`를 tag로 읽으려 해서, 화면에 보이게 하려면 `&lt;` `&gt;`를 써야 합니다. 브라우저는 틀린 HTML도 최대한 고쳐서 보여 주니까 **돌아간다고 맞는 게 아니라는 것**을 계속 의식하게 됐어요.

**🐸 느낀 점**: "Browser는 HTML parser"라는 한 줄이 이 주 내내 머릿속에 남았어요. 브라우저가 HTML을 읽어서 해석하는 프로그램이고, 서버는 그냥 문자열을 보내 주는 쪽이라는 구도가 잡히니까 CGI에서 `print`로 HTML을 출력하던 이유가 완전히 이해됐습니다.

---

## 06. 이미지, 링크, 경로, iframe

> 📂 **pro7web3basic / web2.html** — 원본의 여러 줄을 골라 합친 것 (이메일은 가림). 링크 대상 파일은 같은 폴더의 `web1.html`, `sample.txt`, `sample.dat`, `image/food.jpg`, `kbs/sbs/aa.html`, `mbc/bb.html`

```html
<img src="image/food.jpg" width="100" title="돈가스" alt="살코기" />

<a href="web1.html">web1 문서보기</a>
<a href="web1.html" target="_blank">web1 문서보기(새탭)</a>
<a href="web1.html"><img src="image/food.jpg" width="100"/></a>   <!-- 이미지에 링크 -->
<a href="sample.txt">텍스트 문서보기</a>
<a href="sample.dat">특수 문서보기:해석불가</a>   <!-- 브라우저가 못 읽는 형식은 다운로드 -->
<a href="mailto:example@naver.com">이메일</a>

<a href="kbs/sbs/aa.html">kbs/sbs/aa 문서보기</a>
<a href="mbc/bb.html">mbc/bb 문서보기</a>

<iframe src="web1.html" width="98%" height="100" style="border: none;" name="tiger"></iframe>
```
> 📍 줄 위치: `img` 10행 / `a` 링크 16~21행 / `txt`·`dat` 23~24행 / 이메일 26행 / 폴더 경로 27~28행 / 절대 URL 29행 / `iframe` 38행

링크의 경로 표기는 이렇게 정리했어요. 실습 폴더는 `kbs/sbs/aa.html`, `mbc/bb.html`, `web2.html`처럼 **여러 단계로 나뉜** 구조였습니다.

| 종류 | 예시 | 기준 |
|---|---|---|
| 상대 경로 (현재 파일 기준) | `mbc/bb.html`, `../../web2.html` | 지금 파일이 있는 위치. `..`은 한 단계 위 폴더 |
| 절대 경로 (루트 기준) | `/pro7web3basic/web2.html` | 서버의 맨 위(`/`)부터 |
| 전체 URL | `http://127.0.0.1:5500/.../bb.html` | 프로토콜과 서버 주소까지 전부 |

> 📂 **pro7web3basic / kbs / sbs / aa.html** (이 문서가 `mbc/bb.html`, `web2.html`로 가는 링크를 가짐)
> 📍 줄 위치: 10행 (루트 기준 경로) / 12행 (`../../web2.html`, 두 단계 위) / 13행 (루트 기준 경로)

`target`의 차이도 정리했습니다.

| 값 | 동작 |
|---|---|
| (없음) | 같은 탭에서 이동 |
| `_blank` | 새 탭에서 열기 (표준 값) |
| `_new` | 표준 키워드가 아니라 "`_new`라는 이름의 창"으로 열림 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **이메일 링크.** `<a href="이메일주소">`로만 쓰면 이메일이 아니라 **파일 경로**로 해석돼요. 메일 클라이언트를 열려면 `mailto:`를 붙여야 합니다 (web2.html 26행).
- **`iframe`을 `</a>`로 닫았다.** 40~41행은 `<iframe ... target="tiger">daum 페이지</a>`로 끝나요. `iframe`은 `</iframe>`로 닫아야 하고, `target`은 `iframe`이 아니라 **`<a>`에 쓰는 속성**입니다. 링크를 눌렀을 때 `name="tiger"`인 iframe 안에서 열리게 하려면 `<a href="https://www.daum.net" target="tiger">`로 써야 해요.
- **절대 URL의 폴더 이름.** 29행의 `127.0.0.1:5500/projects/pro3basic/...`는 실제 폴더가 `pro7web3basic`이라, 폴더 이름이 달라서 안 열릴 수 있습니다.
- aa.html의 `/pro7web3basic/mbc/bb.html`은 주석에는 "상대경로"라고 적혀 있지만 `/`로 시작해서 실제로는 **루트 기준 절대 경로**예요.

**🐸 느낀 점**: 경로는 "내 위치에서 상대 파일까지 어떻게 가느냐"를 정확히 적어야 하는 문제라, `../../`를 세는 순간 폴더 구조가 머릿속에 그려져야 했어요. 나중에 프로젝트에서 이미지, CSS, JS 파일을 폴더별로 나눌 때 이 감각이 그대로 필요할 것 같습니다.

---

## 07. table과 form — 데이터를 보여 주고 받는 양식

**table: 표 만들기**

> 📂 **pro7web3basic / web3.html** — 원본 10~45행에서 골라 줄인 것

```html
<table border="1">
    <tr>
        <td width='100' colspan='2'>a</td>   <!-- 열 병합 -->
        <td width='150'>b</td>
        <td width='180' rowspan='2'>c</td>   <!-- 행 병합 -->
    </tr>
    <tr>
        <td> <!-- 하나의 td를 cell이라 함. cell 안에 table도 작성 가능 -->
            <table border="3">...</table>
        </td>
        ...
    </tr>
</table>
```
> 📍 줄 위치: 기본 표 10~20행 (`th`, `td`) / 병합 표 22~45행 (`colspan` 24행, `rowspan` 26행) / cell 안의 표 31~39행

**form: 서버로 보낼 입력 양식**

> 📂 **pro7web3basic / web3.html** — 원본 48~80행에서 입력 요소만 골라 한 form처럼 합친 것

```html
<form action="aa.py" method="get">
    이름: <input type="text" name="name" id="irum" size="30">
    나이: <input type="text" name="age" value="23" readonly>
    비밀번호: <input type="password" name="pwd">
    메세지: <textarea name="msg" cols="50" rows="5">멀티라인 텍스트 박스</textarea>
    학년: <input type="radio" name="hak" value="2" checked>2학년
    과목: <input type="checkbox" name="gwa" value="python">파이썬
    지역: <select name="addr"><option value="c" selected>시청</option>...</select>
    파일: <input type="file" name="fname">
    숨김: <input type="hidden" name="jumsu" value="90">
    <input type="submit" value="전송확인"/>
    <input type="reset" value="입력 취소"/>
</form>
```
> 📍 줄 위치: `form` 48행 / text 49행 / readonly 50행 / password 51행 / textarea 52행 / radio 56~58행 / checkbox 65~67행 / select 70행~ / file 76행 / hidden 77행 / submit·reset 79~80행

| 입력 요소 | 용도 | 포인트 |
|---|---|---|
| `type="text"` | 한 줄 입력 | `size`로 폭 지정 |
| `type="password"` | 비밀번호 | 입력값이 가려짐 |
| `readonly` | 읽기 전용 | 값은 전송되지만 수정 불가 |
| `textarea` | 여러 줄 입력 | `cols`, `rows` |
| `radio` | 하나만 선택 | **같은 `name`끼리 한 그룹** |
| `checkbox` | 여러 개 선택 | 같은 `name`으로 여러 값 전송 가능 |
| `select` | 목록에서 선택 | `multiple`을 쓰면 다중 선택 |
| `file` | 파일 선택 | 전송 방식에 영향 |
| `hidden` | 화면에 안 보이는 값 | 서버로 몰래 전달 |
| `submit` / `reset` | 전송 / 초기화 | |

### 🔧 form의 속성은 무슨 역할?

| 속성 | 역할 | 이번 실습에서 |
|---|---|---|
| `action` | 입력값을 **받아 줄 서버 프로그램의 주소** | `friend.html`은 `cgi-bin/friend.py`, `web3.html`은 `aa.py` |
| `method` | 보내는 방식 `get` / `post` | 03번의 표와 같음 |
| `name` | 서버가 값을 꺼낼 때 쓰는 **key** | `params.get("name")`의 `"name"` |
| `value` | 전송될 **실제 값** (radio, checkbox, hidden은 특히 중요) | `value="남"` → 서버에는 `남`이 감 |
| `id` | 화면 안에서의 **고유 이름표** (CSS, 나중에 JavaScript에서 사용) | `id="irum"` |
| `type="submit"` | 누르면 `action` 주소로 **전송** | |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`action="aa.py"`가 가리키는 파일.** web3.html의 form은 `aa.py`로 보내게 되어 있는데, 제가 받은 `cgi-bin` 폴더 파일(hello, world, my, friend, sangpum)에는 `aa.py`가 없었어요. 그냥 form 모양만 연습한 것이라면 괜찮지만, 실제로 전송하려면 받아 줄 `.py`가 있어야 합니다.
- **`checked`가 두 개.** 성별 radio 두 개(61~62행)에 둘 다 `checked`가 있어요. 같은 `name`이라 하나만 선택되는데, 실제로 열어 보니 **마지막 것인 "여성"이 선택되어 있었어요.** "남성"에 `checked`를 줬어도 소용없는 거죠.
- **`<td width = '180',rowspan ='2'>`** (26행)에는 쉼표가 들어 있어요. 속성 사이는 공백으로 구분해야 해서, 이 쉼표가 있으면 `rowspan`이 제대로 적용되지 않을 수 있습니다.

**🐸 느낀 점**: `name` 속성이 곧 **서버가 값을 꺼내는 key**라는 걸 알고 나니, 03번에서 `params.get("name")`로 읽던 값이 이 `name="name"`에서 온 것이라는 게 한 번에 이어졌어요. HTML의 form과 Python의 `parse_qs`가 같은 약속의 양쪽 끝이었습니다.

---

## 08. CSS — 꾸미는 세 가지 방법과 Selector

CSS 적용 방식은 세 가지를 배웠어요.

| 방식 | 쓰는 곳 | 특징 |
|---|---|---|
| Inline | tag의 `style="..."` | 그 요소 하나에만 직접 적용 |
| Internal | `<head>` 안 `<style>` | 그 문서에서만 적용 |
| External | 별도 `.css` 파일을 `<link>`로 연결 | 여러 HTML 문서에서 같이 사용 |

> 📂 **pro7web3basic / web4css.html** — 원본 8~37행에서 internal / external / inline 부분만 골라 합친 것

```html
<!-- Internal -->
<style type="text/css">
    h1 { font-size: 50px; font-family: 궁서; color: red; }   /* tag 선택자 */
    h2, b { font-size: 20px; color: blue; }
    .c1 { color: silver; }        /* class 선택자 */
    #myid1 { color: cyan; font-style: italic; }   /* id 선택자 */
</style>

<!-- External -->
<link rel="stylesheet" type="text/css" href="css/pro7.css"/>

<!-- Inline -->
<span style="font-size: 30px;color:aqua;">인라인 방식</span>
```
> 📍 줄 위치: `<style>` 8~23행 / tag 선택자 10행, 13행 / class 15행 / id 19행 / external `<link>` 26행 / inline 34행, 37행

| Selector | 쓰는 법 | 중복 |
|---|---|---|
| tag | `h1 { }` | 해당 tag 전부 |
| class | `.c1 { }` → `class="c1"` | class 이름은 **중복 가능** |
| id | `#myid1 { }` → `id="myid1"` | id 이름은 **중복 불가** |

외부 파일 `pro7.css`에서는 **동적 선택자**와 **관계 선택자**를 배웠어요.

> 📂 **pro7web3basic / css / pro7.css** — 원본 2~24행 (주석 일부 생략). `web4css.html`이 `<link href="css/pro7.css">`로 가져다 씀

```css
/* 동적 선택자 */
input:focus { background-color: rgb(100%,100%,0%); }
a:link  { text-decoration: none; }
a:hover { color: orange; font-size: 30px; }

/* 부모, 자식, 자손, 클래스, 아이디 선택 */
b { font-size: 8px; }
div b { font-size: 16px; }                      /* div의 자손 b 전부 */
div > b { font-size: 20px; color: red; }        /* div의 직계 자식 b만 */
div b#hi { font-size: 30px; color: green; }
div b.hello { font-size: 50px; }
```
> 📍 줄 위치: 2행 (`#myid2`) / 13행 (`input:focus`) / 15~16행 (`a:link`, `a:hover`) / 19행 (`b`) / 21행 (`div b`) / 22행 (`div > b`) / 23행 (`div b#hi`) / 24행 (`div b.hello`)

### 🔧 CSS는 어디에 있고, 어떻게 연결될까?

| 위치 | 파일 | 연결하는 코드 | 적용 범위 |
|---|---|---|---|
| Internal | `web4css.html`의 `<style>` | 별도 연결 없음 (같은 파일 안) | 그 문서 하나 |
| External | `css/pro7.css` | `<link rel="stylesheet" href="css/pro7.css">` (`web4css.html` 26행) | 이 `<link>`를 쓰는 **모든 문서** |
| Inline | `web4css.html` 34, 37행 | `style="..."` | 그 tag 하나 |
| External(미니 레이아웃) | `pro7quiz/test.css` | `<link rel="stylesheet" href="test.css">` (`main.html`) | main.html |

| 코드 | 역할 |
|---|---|
| `<link rel="stylesheet" href="...">` | "이 파일을 **CSS로 읽어 와라**"는 연결 tag. `rel`은 파일의 **종류**, `href`는 **위치**예요 |
| `href="css/pro7.css"` | 상대 경로. 06번에서 배운 대로 **지금 HTML 위치 기준**이라 `css` 폴더 안의 파일을 찾아가요 |

`div b`와 `div > b`가 헷갈려서, 실제 브라우저에 띄워서 계산된 값을 확인해 봤습니다.

| HTML | 적용된 크기와 색 | 이유 |
|---|---|---|
| `<div><b>` (직계 자식) | 20px, 빨강 | `div > b`가 `div b`보다 나중에 있어서 이김 |
| `<div><span><b>` (손자) | 16px, 파랑 | 직계가 아니라서 `div b`만 적용 |
| `<div><b id="hi">` | 30px, 초록 | id를 쓴 선택자가 더 구체적 |
| `<div><b class="hello">` | 50px, 빨강 | 크기는 class 선택자가, 색은 `div > b`가 적용 |
| `div` 밖의 `<b>` | **8px**, 파랑 | 아래 설명 |

마지막 줄이 제일 재밌었어요. web4css.html은 internal에서 `h2, b { font-size: 20px; }`를 지정했는데, 실제 크기는 **8px**이었어요. 이유는 `<link>`로 연결한 external CSS(`b { font-size: 8px; }`)가 internal `<style>`보다 **아래에 있어서**, 우선순위가 같으면 **나중에 읽힌 규칙이 이기기** 때문이었습니다. 색(파랑)은 external에 없어서 internal 값이 그대로 남았고요.

그리고 `<h2 class="c1">`은 tag 선택자(`h2` 파랑)보다 class 선택자(`.c1` 은색)가 더 구체적이라 **은색**으로 나왔습니다.

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **form 안에 `<tr>`, `<td>`만 있고 `<table>`이 없다.** 47~57행은 `<form>` 안에 `<tr>`과 `<td>`가 있는데 여는 `<table>` tag가 없이 `</table>`만 있어요. 또 `<input type="text" name="id"</td>`처럼 input의 `>`가 빠져 있어요. 브라우저가 알아서 고쳐 줘서 보이긴 하지만, 표 모양의 입력 양식이 되려면 `<table>`로 감싸고 `>`를 닫아야 합니다.
- **CSS는 순서가 중요하다.** 위에서 확인한 `b`가 8px이 된 경우처럼, 같은 우선순위에서는 **파일 안에서 나중에 오는 규칙이 이긴다**는 걸 직접 값으로 봤어요.

**🐸 느낀 점**: CSS가 "그냥 색 입히는 문법"이 아니라 **어떤 규칙이 이기는지를 정하는 규칙 싸움**이라는 걸 이번에 알았어요. 코드를 바꿔 가며 크기가 8px, 16px, 20px로 바뀌는 걸 보니까 우선순위를 암기하는 게 아니라 "더 구체적이거나, 더 나중이거나"로 이해하게 되더라고요.

---

## 09. 미니 레이아웃 — nav + iframe + footer

배운 걸 모아서 **왼쪽 메뉴를 누르면 오른쪽 본문 영역만 바뀌는** 페이지를 만들었습니다.

> 📂 **pro7quiz / main.html** — 원본 5~35행쯤에서 골라 줄인 것 (`<head>` 의 Bootstrap 버튼 부분은 생략). 본문 `iframe`이 처음 보여 주는 파일은 **home.html**, 메뉴 링크 대상은 **menu1.html · menu2.html · home.html**

```html
<link rel="stylesheet" href="test.css">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet">

<nav>
    <a class="menu-title">메뉴</a>
    <a href="menu1.html" target="본문">여기 갈래</a>
    <a href="menu2.html" target="본문">이거 좋아</a>
    <a href="home.html" target="본문">홈페이지</a>
</nav>

<div class="content">
    <header><img src="imagess/header.jpg" alt="머리글 배너"></header>
    <iframe name="본문" src="home.html"></iframe>
    <footer>
        <p>(주) 에이콘 아카데미 ... 관리: 홍길동</p>
    </footer>
</div>
```
> 📂 **pro7quiz / test.css** — 원본에서 `nav`, `nav a`, `.content`, `iframe` 규칙만 골라 줄인 것

```css
nav { float: left; width: 120px; font-size: 18px; }
nav a { display: block; text-decoration: none; margin: 0 0 80px 10px; }
.content { float: left; width: 500px; }
iframe { width: 150%; height: 300px; border: none; display: block; }
```
> 📍 줄 위치: main.html css 연결 5~6행 / Bootstrap 버튼 7~10행 / `nav` 15~20행 / `.content` 23행~ / `header` 25행 / `iframe` 30행 / `footer` 32행 / test.css: `nav` 1행 / `.menu-title` 9행 / `nav a` 15행 / `.content` 23행 / `header` 29행 / `iframe` 35행 / `footer` 43행

| 파일 | 역할 |
|---|---|
| `main.html` | 화면의 **틀.** 왼쪽 `nav`, 오른쪽 `iframe`, 아래 `footer`를 배치 |
| `home.html` | `iframe`이 **처음에 보여 주는** 본문 (`<iframe src="home.html">`) |
| `menu1.html`, `menu2.html` | 메뉴 링크를 눌렀을 때 `iframe` 안에 **교체되어 뜨는** 본문 |
| `test.css` | main.html의 **모양**(왼쪽 메뉴 폭, 본문 폭, 배치) |
| `imagess/header.jpg` | 맨 위 배너 이미지 |

핵심은 `<a target="본문">`과 `<iframe name="본문">`이 **같은 이름으로 연결**된다는 거예요. 링크를 누르면 그 페이지가 해당 이름의 iframe 안에서 열립니다. 06번에서 `target`이 `<a>`의 속성이라고 배운 게 여기서 제대로 쓰였어요.

| 속성 / 기능 | 역할 |
|---|---|
| `float: left` | 요소를 왼쪽으로 띄워서 옆에 다른 요소가 나란히 오게 함 |
| `display: block` | `a` 같은 inline 요소를 block처럼 한 줄씩 차지하게 함 |
| `iframe name` + `a target` | 링크 클릭 결과를 특정 iframe에만 표시 |
| Bootstrap `btn btn-primary` | CSS를 직접 쓰지 않고 class 이름만으로 버튼 스타일 적용 |

### 🔨 오늘의 삽질 (복습하다 발견한 것)

- **`<a class="menu-title">메뉴</p>`** (main.html 16행)는 `<a>`를 `</p>`로 닫고 있어요. `</a>`가 맞습니다.
- **Bootstrap 버튼이 `<head>` 안에 있다** (7~10행). `<button>`은 `<body>` 안에 있어야 해요.
- **`color: color black;`** (test.css 17행)는 문법이 틀려서 이 줄은 무시돼요. `color: black;`이 맞습니다.

**🐸 느낀 점**: `float`로 영역을 나란히 놓고 `iframe`에 `target`을 연결하니 홈페이지의 기본 골격이 만들어지는 게 신기했어요. 그리고 Bootstrap은 `class="btn btn-primary"` 한 줄로 버튼이 완성돼서, "직접 CSS를 짜는 것"과 "만들어진 CSS를 가져다 쓰는 것"의 차이를 한눈에 봤습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| `HTTPServer`가 WEEK 07의 socket 서버와 어떻게 이어지는지 설명할 수 있다 | 🟢 |
| CGI에서 header → 빈 줄 → body 순서로 응답을 만들 수 있다 | 🟢 |
| GET과 POST가 CGI에서 어디로 들어오는지 설명할 수 있다 | 🟢 |
| 웹페이지에서 MariaDB 데이터를 읽어 표로 출력할 수 있다 | 🟢 |
| block / inline tag와 상대 경로 / 절대 경로를 구분할 수 있다 | 🟢 |
| form의 `name`이 서버의 key가 된다는 걸 설명할 수 있다 | 🟢 |
| CSS Selector 우선순위를 설명할 수 있다 | 🟡 |
| `float`로 레이아웃을 직접 잡을 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

방산 AI도 결국 사람이 결과를 **브라우저로 보는** 순간이 있습니다. 모델이 탐지한 결과, 정비 이력 분석, 센서 데이터 요약을 상황판 같은 웹 화면에 띄우려면, 서버가 데이터를 읽어서 HTML로 만들어 내보내는 이번 주의 구조가 가장 작은 모양이라고 생각했어요. `sangpum.py`가 DB를 읽어 표로 출력하는 흐름은 "AI 모델의 출력을 DB에서 꺼내 화면에 보여 주는 대시보드"의 원형이었습니다. 또 이번 주에 확인한 것처럼 **GET은 값이 주소창에 그대로 드러나고** 오타 하나가 조용히 틀린 결과를 만들 수 있어서, 방산처럼 보안과 정확성이 중요한 곳에서는 어떤 방식으로 값을 보내고 어떻게 검증하느냐가 기본기라는 점도 이어서 느꼈습니다.

## NEXT

HTML과 CSS로 화면의 뼈대와 모양을 만들었으니, 다음은 그 화면을 **움직이게 만드는** 쪽으로 넘어갑니다. 🐸
