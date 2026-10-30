> ⚠️ **이 문서의 `📍` 표시는 정리용 참고 메모입니다.**
> 네이버 블로그에 올릴 때는 지우고 올리세요. 원본 파일(socket_test.py, socket1server.py 등)에서 코드 위치를 빠르게 찾기 위한 개인용 태그입니다.

---

# WEEK 07 — Network: Socket으로 두 프로그램이 대화하게 만들기

안녕하세요, 개구리연구소장 피터입니다 🐸

지난주엔 Python이 DB 서버에 접속해서 데이터를 받아왔죠. 이번 주는 그 "접속"이 도대체 어떻게 이루어지는지, 한 층 아래로 내려가 봤습니다. Network 파트, 그중에서도 **Socket 통신**이에요. 서버 프로그램 하나와 client 프로그램 하나를 직접 짜서, 서로 메시지를 주고받게 만들었습니다. 지난주에 `connect()` 한 줄로 끝나던 게 사실은 이런 일이었구나 싶더라고요 ㅋㅋㅋ

## 이번 주에 다룬 것들

- Network / Networking 개념과 Client-Server 모델 이해하기
- Socket이 무엇인지 (프로그램이 네트워크로 데이터를 내보내고 받는 "창구")
- TCP vs UDP 차이 구분하기
- `getservbyname()`으로 서비스별 port 번호 확인하기 (http 80, https 443 ...)
- `getaddrinfo()`으로 웹서버의 IP 주소 조회하기
- 1회용 서버 / client 만들기 (`bind` → `listen` → `accept` → `recv`)
- `while True`로 서비스를 계속 유지하는 서버 만들기
- 서버가 client에게 응답 메시지 보내기 (`send`)
- `encode()` / `decode()`로 문자열 ↔ bytes 변환하기
- `try / except / finally`로 소켓 정리하기

---

## 01. 개념 먼저 — Network, Socket, TCP/UDP

코드 전에 용어부터 정리하고 들어갔어요. 헷갈리기 쉬운 것들이라 표로 묶었습니다.

| 용어 | 한 줄 정리 |
|---|---|
| Network | 두 대 이상의 컴퓨터나 장치를 연결해서 데이터를 주고받게 만든 통신 환경 |
| Networking | Network를 만들고, 연결하고, 통신하게 하는 모든 활동 (TCP/IP 통신, Socket 통신, 인터넷 연결 ...) |
| Socket | 프로그램이 Network로 데이터를 보내거나 받기 위한 실제 "창구". 데이터를 보내려면 반드시 Socket을 열어서 써보내고, 받으려면 Socket에서 읽어야 함 |

그리고 Socket 통신의 두 가지 방식입니다.

| 구분 | TCP | UDP |
|---|---|---|
| 연결 방식 | 연결을 맺은 뒤 통신 (연결지향) | 연결 없이 바로 전송 (비연결지향) |
| 특징 | 신뢰성 있게 데이터를 전달 | 빠르게 전달 |
| 비유 | 전화 (먼저 연결하고 대화) | 엽서 (그냥 던져 넣기) |

이번 실습은 전부 TCP였어요. 코드에서 `SOCK_STREAM`이 TCP를 뜻합니다.

> 📍 socket_test.py 1~17행 (개념 주석: 네트워크 1~4행 / socket 6~12행 / TCP 14~15행 / UDP 17행)

**🐸 느낀 점**: "Socket = 프로그램과 프로그램이 데이터를 주고받는 연결 지점"이라는 설명이 처음엔 추상적이었는데, 뒤에서 직접 서버/client를 만들고 나니 "아, 정말 문 하나 열고 거기로 말을 주고받는 거네" 하고 이해가 됐습니다. 이론을 먼저 읽고 코드로 확인하는 순서가 이번에도 잘 맞았어요.

---

## 02. 서비스별 Port 번호와 서버 IP 조회

Network에서 컴퓨터를 구분하는 게 IP라면, 그 컴퓨터 안에서 "어느 프로그램으로 가는 문이냐"를 구분하는 게 port 번호입니다.

```python
import socket

print(socket.getservbyname('http', 'tcp'))   # 80
print(socket.getservbyname('https', 'tcp'))  # 443
print(socket.getservbyname('ftp', 'tcp'))    # 21  파일전송
print(socket.getservbyname('ssh', 'tcp'))    # 22  원격접속
print(socket.getservbyname('smtp', 'tcp'))   # 25  메일전송
print(socket.getservbyname('pop3', 'tcp'))   # 110 메일수신

# 특정 웹서버의 IP address 확인
print(socket.getaddrinfo('www.daum.net', 443, proto=socket.SOL_TCP))
print(socket.getaddrinfo('www.naver.com', 443, proto=socket.SOL_TCP))
```
> 📍 socket_test.py 19행 (import) / 21~26행 (port 조회) / 29~32행 (getaddrinfo: daum 30행, naver 32행)

| 서비스 | Port | 용도 |
|---|---|---|
| http | 80 | 웹 |
| https | 443 | 보안 웹 |
| ftp | 21 | 파일 전송 |
| ssh | 22 | 원격 접속 |
| smtp | 25 | 메일 전송 |
| pop3 | 110 | 메일 수신 |

**🐸 느낀 점**: WEEK 06에서 MariaDB에 붙을 때 썼던 `port=3305`가 바로 이 port 번호였다는 걸 이제야 제대로 연결했어요. 웹은 80/443, 메일은 25/110처럼 서비스마다 약속된 문이 있고, 우리가 만드는 서버는 7788, 8888처럼 비어 있는 번호를 골라 쓰는 거더라고요. DB 접속 코드가 그냥 "외우는 설정값"에서 "이유가 있는 값"으로 바뀌었습니다.

---

## 03. 1회용 서버와 Client — 가장 작은 통신

먼저 메시지 하나만 받고 끝나는 가장 작은 서버를 만들었습니다.

**서버 (socket1server.py)**

```python
from socket import *

serversock = socket(AF_INET, SOCK_STREAM)  # socket(소켓종류, 소켓유형)
serversock.bind(('192.168.0.35', 8888))    # 서버의 IP와 port를 연결(바인딩)
serversock.listen(5)                       # 연결 대기 상태로 전환. 최대 대기 5개
print('서버 서비스 중...')

conn, addr = serversock.accept()           # client가 접속할 때까지 기다림
print('client addr : ', addr)

msg = conn.recv(1024).decode()             # 최대 1KB 수신 후 문자열로 변환
print('from client message :', msg)

conn.close()
serversock.close()
```
> 📍 socket1server.py 1~22행 (전체) / bind 6행 / listen 9행 / accept 13행 / recv 17행 / close 21~22행

**Client (socket1client.py)**

```python
from socket import *

clientsock = socket(AF_INET, SOCK_STREAM)
clientsock.connect(('192.168.0.35', 8888))       # 서버에 연결
clientsock.send('안녕하세요. 서버님'.encode())     # 서버에 데이터 전송
clientsock.close()                               # 연결 종료
```
> 📍 socket1client.py 1~8행 (전체) / connect 5행 / send 6행 / close 8행

실행 순서가 중요했어요. **서버를 먼저 켜 두고 → client를 실행 → 서버가 메시지를 받고 종료.**

서버가 거치는 단계를 정리하면 이렇습니다.

| 단계 | 함수 | 하는 일 |
|---|---|---|
| 1 | `socket()` | 소켓 객체 생성 |
| 2 | `bind()` | 내 IP + port를 소켓에 연결 |
| 3 | `listen()` | 접속을 기다리는 상태로 전환 (대기 큐 크기 지정) |
| 4 | `accept()` | client 접속을 받아들임 (접속할 때까지 멈춰서 대기) |
| 5 | `recv()` / `send()` | 데이터 수신 / 송신 |
| 6 | `close()` | 연결 종료 |

client는 `socket()` → `connect()` → `send()` → `close()`로 훨씬 짧습니다.

### 🔨 오늘의 삽질

`encode()`와 `decode()`가 왜 붙어 있는지가 제일 헷갈렸는데, Network로는 문자열이 아니라 **bytes**만 오갈 수 있기 때문이었어요. 보낼 땐 `encode()`로 bytes로 바꾸고, 받을 땐 `decode()`로 문자열로 되돌려야 합니다. 그냥 `send('안녕')`처럼 문자열을 넘기면 `TypeError`가 나는 걸 확인했어요.

**🐸 느낀 점**: 서버를 켜 놓으면 `accept()`에서 프로그램이 멈춰 있고, client를 실행하는 순간 그 멈춤이 풀리면서 메시지가 찍히는 장면이 정말 신기했어요. "서버는 기다리는 쪽, client는 먼저 찾아가는 쪽"이라는 Client-Server 모델이 눈앞에서 움직이는 걸 본 거라서요. 같은 컴퓨터 안에서 두 프로그램이 대화하는 게 이렇게 간단한 코드로 된다는 것도 놀라웠습니다.

---

## 04. 계속 살아있는 서버 — while True와 양방향 통신

1회용 서버는 한 번 받고 끝나버려서 실제 서비스 같지 않죠. 그래서 `while True`로 서버를 **계속 유지**하고, client에게 응답까지 돌려주는 버전을 만들었습니다.

**서버 (socket2server.py)**

```python
import socket
import sys

HOST = ''       # 비워두면 사용 가능한 주소 모두 허용
PORT = 7788
serversock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    serversock.bind((HOST, PORT))
    serversock.listen(5)
    print('서버(무한 루핑) 서비스 중...')

    while True:
        conn, addr = serversock.accept()
        print('client info : ', addr[0], ' ', addr[1])
        print(conn.recv(1024).decode())      # 수신 메시지 출력
        # client에게 응답 전송
        conn.send(('from server :' + str(addr[1]) + '행운을 빌게').encode('utf_8'))

except Exception as e:
    print('err :', e)
    sys.exit()

finally:
    conn.close()
    serversock.close()
```
> 📍 socket2server.py 1~29행 (전체) / HOST 4~5행 / PORT 6행 / try 9행 / bind 10행 / listen 11행 / while 14행 / accept 15행 / 원본 print 16행 / recv 17행 / send 19행 / except 23~25행 / finally 27~29행

**Client (socket2client.py)**

```python
from socket import *

clientsock = socket(AF_INET, SOCK_STREAM)
clientsock.connect(('192.168.0.35', 7788))
clientsock.send('안녕 반가워요'.encode())
print('수신자료:', clientsock.recv(1024).decode())   # 서버의 응답 받기

clientsock.close()
```
> 📍 socket2client.py 1~9행 (전체) / connect 5행 / send 6행 / 응답 수신 7행 / close 9행

| 구분 | 1회용 서버 (socket1) | 유지형 서버 (socket2) |
|---|---|---|
| 반복 | 한 번 받고 종료 | `while True`로 계속 접속 대기 |
| 통신 방향 | client → 서버 (단방향) | client ↔ 서버 (양방향, 응답 전송) |
| 주소 지정 | 특정 IP로 bind | `HOST = ''`로 모든 주소 허용 |
| 예외 처리 | 없음 | `try / except / finally` |

참고로 socket2client.py 맨 아래 주석에는 "server가 메세지 수신 후 종료"라고 적혀 있는데, 이건 1회용 서버(socket1)에서 복사해 온 설명이에요. 유지형 서버는 `while True`라서 client가 끝나도 종료되지 않고 다음 접속을 계속 기다립니다.

`HOST = ''`는 "이 컴퓨터가 가진 모든 네트워크 주소에서 접속을 받겠다"는 뜻입니다. 코드를 보면 바로 위에 `'192.168.0.35'`를 적었다가 다음 줄에서 `''`로 덮어쓰는데, 둘 중 뒤에 쓴 값이 최종으로 적용돼요.

### 🔨 오늘의 삽질

**1) 서버 로그에 port 번호가 안 찍히는 문제.** 원본 코드는 이렇게 쓰여 있었어요.

```python
print('client info : ', addr[0]), ' ', addr[1]
```

괄호가 `addr[0]` 바로 뒤에서 닫혀서, `print`는 IP만 출력하고 뒤의 `' ', addr[1]`은 그냥 버려지는 표현식이 되어버립니다. 에러도 안 나서 눈치채기 어려웠어요. 실제로 돌려보니 `client info :  127.0.0.1`까지만 나오고 port는 안 보였습니다. 괄호를 끝으로 옮겨서 `print('client info : ', addr[0], ' ', addr[1])`로 고쳐야 둘 다 출력돼요.

**2) `finally`의 `conn.close()` 위험.** `conn`은 `accept()`가 성공해야 만들어지는 변수인데, `bind()`에서 먼저 에러가 나면 `conn`이 아예 없어서 `finally`에서 또 `NameError`가 납니다. WEEK 06 로그인 코드에서 `conn = None`을 먼저 두고 `if conn:`으로 닫던 패턴이 여기서도 필요했어요. 또 반복 루프 안에서 client마다 `conn.close()`를 안 해주는 점도 개선 포인트였습니다.

**🐸 느낀 점**: 에러 메시지 없이 조용히 틀리는 코드가 제일 무섭다는 걸 배웠어요. 괄호 위치 하나로 출력이 달라지는데 프로그램은 멀쩡히 돌아가니까요. 그리고 같은 `try / except / finally` 패턴이 DB에서도, Socket에서도 똑같이 "자원을 안전하게 닫는 용도"로 쓰이는 걸 보면서, 이게 특정 라이브러리의 문법이 아니라 **설계 습관**이라는 걸 느꼈습니다. 응답에 `addr[1]`(client port)을 넣어 보낸 것도 "서버가 각 client를 구분하는 방법"을 눈으로 볼 수 있어서 재밌었어요. 접속할 때마다 번호가 달라지거든요.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| Socket이 무엇인지, TCP와 UDP 차이를 설명할 수 있다 | 🟢 |
| 서버의 `bind → listen → accept → recv` 흐름을 설명할 수 있다 | 🟢 |
| `encode()` / `decode()`가 왜 필요한지 설명할 수 있다 | 🟢 |
| client와 서버를 직접 짜서 메시지를 주고받을 수 있다 | 🟢 |
| `while True` 서버에서 자원 정리(`close`)를 안전하게 할 수 있다 | 🟡 |
| 이 서버가 한 번에 한 client만 처리한다는 한계를 설명할 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

방산 시스템은 센서, 통제소, 분석 서버처럼 서로 다른 장치들이 네트워크로 데이터를 주고받는 구조가 기본입니다. 이번에 만든 "서버가 대기하다가 client의 데이터를 받고 응답한다"는 구조는, 센서가 보낸 데이터를 서버가 받아서 AI 모델에 넘기는 파이프라인의 가장 작은 모형이라고 생각했어요. 또 이번엔 서버 쪽에서 아무 검증 없이 받은 데이터를 그대로 출력했는데, 실제 환경에서는 외부에서 들어오는 데이터를 믿지 않는 것(WEEK 06의 SQL Injection과 같은 원리)이 보안의 출발점이라는 점도 이어서 느꼈습니다.

## NEXT

지금 서버는 한 번에 한 client만 처리하는 구조라서, 이 한계를 어떻게 넘어갈지가 다음 궁금증입니다. 🐸
