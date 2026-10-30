> ⚠️ **이 문서의 `📍` 표시는 정리용 참고 메모입니다.**
> 네이버 블로그에 올릴 때는 지우고 올리세요. 원본 파일(db1.py, db2.py, db3maria.py 등)에서 코드 위치를 빠르게 찾기 위한 개인용 태그입니다.

---

# WEEK 06 — Python + SQL: 코드로 데이터베이스를 직접 다루다

안녕하세요, 개구리연구소장 피터입니다 🐸

SQL 3주를 마무리하고, 이번 주는 드디어 Python과 SQL을 합쳤습니다. 지금까지는 HeidiSQL 화면에서 쿼리를 직접 눌러서 실행했는데, 이번엔 Python 코드가 대신 DB에 접속해서 쿼리를 날리고 결과를 받아옵니다. WEEK 02.5에서 계정 만들고 접속하던 그 MariaDB를 이제 코드로 부르는 거예요. 솔직히 이 주가 제일 "개발자가 된 느낌"이 났습니다 ㅋㅋㅋ

## 이번 주에 다룬 것들

- SQLite로 DB 연동 흐름 익히기 (`connect` → `cursor` → `execute` → `commit` → `close`)
- `:memory:` DB와 파일 DB의 차이 이해하기
- `fetchone()` / `fetchall()` / cursor 순회로 결과 읽기
- Parameter binding(`?`, `%s`)으로 안전하게 쿼리 실행하기
- SQL Injection이 왜 위험한지 이해하고 방어하기
- MariaDB 연동: `mysqlclient`(`MySQLdb`) 설치와 `connect()` 설정
- 연결 정보를 코드에서 분리하기: dict → `json` 파일 → `.env` 파일
- `try / except / finally`로 `rollback()`과 `close()` 처리하기
- INSERT / UPDATE / DELETE 후 반환값(영향받은 행 수) 활용하기
- JOIN 쿼리를 Python에서 실행해서 로그인 기능 만들어보기
- ERD 툴(vuerd)로 jikwon / buser / gogek 관계 그려보기

---

## 01. SQLite — 서버 없이 가볍게 시작하기

먼저 Python에 기본으로 들어 있는 SQLite로 "DB 연동이 어떤 흐름인지" 감을 잡았습니다. 서버를 따로 돌릴 필요가 없는 경량 DBMS라서 연습용으로 딱이었어요.

```python
import sqlite3

conn = sqlite3.connect(':memory:')  # RAM에서만 작업. 휘발성
# conn = sqlite3.connect('exam.db') # 파일에 데이터 보관

try:
    cur = conn.cursor()   # SQL 실행을 담당하는 객체

    cur.execute("create table if not exists friends(name text, phone text, addr text)")

    # 값을 직접 붙이지 않고 ? 자리에 tuple로 넘긴다 (parameter binding)
    cur.execute("insert into friends values(?,?,?)", ('이기자','111-2222','서초2동'))

    # 여러 행은 executemany
    datas = (('신기한','111-3333','역삼1동'),('신기루','111-4444','역삼2동'))
    cur.executemany("insert into friends values(?,?,?)", datas)
    conn.commit()

    cur.execute("select name,addr,phone from friends")
    for r in cur:
        print(r[0] + '님의 주소는 ' + r[1] + ' ' + r[2])
except Exception as e:
    print('err : ', e)
    conn.rollback()
finally:
    conn.close()
```
> 📍 db1.py 9행 (`:memory:`) / 15행 (create) / 19행, 22행 (`?` binding) / 25행 (executemany) / 26행 (commit) / 35~37행 (cursor 순회) / 38~42행 (예외처리)

**🐸 느낀 점**: `connect → cursor → execute → commit → close`, 이 다섯 단계가 앞으로 만날 모든 DB 연동의 뼈대라는 걸 여기서 몸에 익혔어요. 특히 `commit()`을 빼먹으면 입력한 게 날아간다는 게, WEEK05에서 배운 Transaction이랑 그대로 이어져서 반가웠습니다. `:memory:`는 프로그램이 끝나면 데이터가 싹 사라지는 "연습장" 같은 느낌이라 부담 없이 실험하기 좋았고요.

---

## 02. MariaDB 연동 — 드디어 진짜 서버에 접속

이제 SQLite가 아니라 진짜 서버에 떠 있는 MariaDB에 붙어봅니다. 준비물은 두 가지였어요. 서버 위치를 알려줄 **IP 주소**, 그리고 연결용 **Driver module** (`pip install mysqlclient`).

```python
import MySQLdb

conn = MySQLdb.connect(
    host='127.0.0.1',   # 192.168.x.x, localhost 등
    user='root',
    password='비밀번호',    # 실제 비밀번호는 코드에 쓰지 않는다 (아래 03번 참고)
    database='test',
    port=3305,          # MariaDB/MySQL 서버 포트
    charset='utf8'
)
cursor = conn.cursor()
```
> 📍 db2.py 6~8행 (설치/import) / 12~18행 (연결 정보 방법1) / 23~30행 (방법2: dict)

연결 정보를 dict로 모아두면 `MySQLdb.connect(**config_data)`처럼 한 번에 풀어서 넘길 수 있습니다.

> 📍 db2.py 43행

**🐸 느낀 점**: WEEK 02.5에서 HeidiSQL에 입력하던 항목(host, user, password, port, database)이 `connect()` 인자랑 정확히 일치하더라고요. "GUI가 대신 해주던 일을 코드로 쓰면 이렇게 되는구나"가 바로 체감됐습니다. 그리고 `charset='utf8'`을 빼먹으면 한글이 깨진다는 것도 WEEK 02.5의 삽질이 그대로 되살아났어요 ㅋㅋ

---

## 03. 연결 정보를 코드에서 분리하기 — dict → json → .env

처음엔 `password='비밀번호'`처럼 코드 안에 연결 정보를 그냥 적었는데, 이러면 코드를 공유하거나 GitHub에 올리는 순간 비밀번호도 같이 공개됩니다. 그래서 세 가지 방법을 단계적으로 배웠어요.

```python
# 방법3) 별도 json 파일에서 읽기
import json
with open('dbconnect.json', mode='r', encoding='utf-8') as f:
    config_data = json.load(f)

# 방법4) .env 파일에서 읽기 (환경 설정 값을 코드와 분리)
# pip install python-dotenv
from dotenv import load_dotenv
import os

load_dotenv()
config = {
    'host': os.getenv('DB_HOST'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME'),
    'port': int(os.getenv('DB_PORT')),   # port는 숫자로 변환
    'charset': os.getenv('DB_CHARSET')
}
```
> 📍 json 방식: db2.py 35~38행 / .env 방식: db3maria.py 10~24행

| 방법 | 연결 정보 위치 | 장점 | 한계 |
|---|---|---|---|
| 코드에 직접 작성 | `.py` 파일 안 | 가장 간단 | 코드 공유 시 비밀번호 노출 |
| `json` 파일 | `dbconnect.json` | 코드와 설정 분리 | 파일이 노출되면 똑같이 위험 |
| `.env` 파일 | `.env` + `os.getenv()` | 환경별(개발/운영) 설정 교체 쉬움 | `.env`도 Git에 올리면 안 됨 (`.gitignore` 필수) |

`dbconnect.json`에는 `charset` 항목이 없고, `.env` 쪽에는 `DB_CHARSET`을 따로 넣어 두었어요. 같은 정보를 두 방식으로 옮기면서 항목이 하나 달라진 셈인데, 한글을 다루려면 `charset`이 꼭 필요하니 json 쪽에도 넣어 두는 게 안전합니다.

### 🔨 오늘의 삽질

`os.getenv('DB_PORT')`는 항상 **문자열**로 돌아오는데, `connect()`의 `port`는 숫자를 받아야 해서 `int()`로 감싸야 했습니다. 처음엔 이걸 몰라서 연결이 안 됐어요. `.env`는 값이 전부 문자열이라는 걸 이때 배웠습니다.

**🐸 느낀 점**: 설정을 코드 밖으로 빼는 게 "귀찮은 추가 작업"이 아니라 보안의 기본이라는 걸 알게 됐어요. 방산 쪽은 접속 정보 하나 새는 게 큰 사고로 이어질 수 있으니, 이 습관은 취업 전에 확실히 들여놔야겠다고 생각했습니다. (그래서 이 글의 코드에도 비밀번호는 `****`로 가렸습니다 🐸)

---

## 04. CRUD를 코드로 — INSERT / UPDATE / DELETE / SELECT

HeidiSQL에서 하던 `sangdata` 테이블 작업을 Python으로 똑같이 해봤습니다.

```python
# 자료 추가: %s 자리에 tuple로 값을 넘긴다
isql = "insert into sangdata values(%s,%s,%s,%s)"
ins_data = 6, '커피', 10, 5000
cursor.execute(isql, ins_data)
conn.commit()    # 원격 DB에 저장됨

# 자료 수정: 영향받은 행 수를 반환한다
usql = "update sangdata set sang=%s,su=%s,dan=%s where code=%s"
cou = cursor.execute(usql, ('콜라', 11, 3000, 6))
print("수정 갯수 : ", cou)
conn.commit()

# 자료 삭제
dsql = "delete from sangdata where code=%s"
cou = cursor.execute(dsql, ('6',))
if cou != 0:
    print('삭제 성공')
else:
    print('삭제 실패')
conn.commit()
```
> 📍 db2.py INSERT 54~60행 / UPDATE 70~77행 / DELETE 87~96행

읽을 때는 같은 결과를 여러 방식으로 꺼내볼 수 있었습니다.

```python
sql = "select code,sang,su,dan from sangdata"

cursor.execute(sql)
for data in cursor.fetchall():       # 전체를 한 번에 가져와서 순회
    print("%s %s %s %s" % data)

cursor.execute(sql)
for data in cursor:                  # cursor 자체를 순회
    print(data[0], data[1], data[2], data[3])

cursor.execute(sql)
for code, sang, su, dan in cursor:   # tuple unpacking
    print(code, sang, su, dan)
```
> 📍 db2.py 99~119행

**🐸 느낀 점**: `execute()`가 insert/update/delete에서는 "성공한 행 수"를 돌려준다는 걸 알고 나니, "삭제 성공/실패"를 눈으로 확인하는 메시지를 넣을 수 있었어요. 그리고 `for code, sang, su, dan in cursor:`처럼 tuple unpacking으로 읽는 방식이 WEEK01~02에서 배운 Python 문법 그대로라서, "아 SQL 결과도 결국 그냥 tuple이구나" 하고 한 번에 이해됐습니다. 두 언어가 이렇게 자연스럽게 만나는 순간이 제일 재밌었어요.

---

## 05. SQL Injection — 문자열을 직접 붙이면 안 되는 이유

삭제 쿼리를 쓰면서 세 가지 방식을 비교해봤습니다.

```python
code = '6'

# 1) 문자열 연결 — 위험
dsql = "delete from sangdata where code=" + code

# 2) format() — 이것도 위험
dsql = "delete from sangdata where code='{0}'".format(code)

# 3) parameter binding — 권장
dsql = "delete from sangdata where code=%s"
cursor.execute(dsql, (code,))
```
> 📍 db2.py 80~90행

| 방식 | 사용자 입력이 SQL에 섞이는가 | 평가 |
|---|---|---|
| 문자열 연결 `+` | 입력값이 SQL 문장의 일부가 됨 | 위험 (SQL Injection 가능) |
| `format()` | 마찬가지로 SQL 문장에 섞임 | 위험 |
| `%s` + tuple 전달 | 값은 값으로만 처리됨 | 안전 (권장) |

SQL Injection은 사용자가 입력창에 SQL 조각을 끼워 넣어서, 개발자가 의도하지 않은 쿼리를 실행시키는 해킹 기법이라고 배웠습니다. 예를 들어 `code` 자리에 `6 or 1=1` 같은 값이 들어오면, 연결 방식에서는 "전부 삭제"가 되어버릴 수 있다는 거예요.

**🐸 느낀 점**: 수업에서 "secure coding 가이드라인에 맞게 짜라"는 말을 들었는데, 처음엔 막연했거든요. 그런데 `+`로 붙이는 코드와 `%s`로 넘기는 코드를 나란히 놓고 보니, 차이가 딱 한 줄인데 보안은 하늘과 땅 차이라는 게 확 와닿았습니다. 앞으로 DB 코드를 짜면 `%s`/`?` binding이 "습관"이 되도록 만들겠습니다.

---

## 06. 미니 프로젝트 — 직원 로그인 기능 만들기

배운 걸 한데 모아서, **직원번호와 이름을 입력하면 로그인되고 소속 부서 정보까지 보여주는** 프로그램을 만들었습니다. WEEK04에서 배운 `LEFT OUTER JOIN`이 여기서 실전으로 쓰입니다.

```python
def LoginFunc():
    conn = None
    try:
        conn = MySQLdb.connect(**config)
        cursor = conn.cursor()

        jikwon_no = input("직원번호:")
        jikwon_name = input("직원이름:")
        if jikwon_no == "" or jikwon_name == "":
            print("로그인 정보를 입력하세요")
            return

        sql = """
            select
            j.jikwonno as 직원번호, j.jikwonname as 직원명,
            b.busername as 부서명, j.jikwonjik as 직급, j.jikwongen as 성별
            from jikwon j
            left outer join buser b on j.busernum = b.buserno
            where jikwonno=%s and jikwonname=%s
        """
        cursor.execute(sql, (jikwon_no, jikwon_name))

        data = cursor.fetchone()
        if data:
            print("로그인 성공~~~")
            print("직원번호 : ", data[0])
            print("직원명 : ", data[1])
            print("부서명 : ", data[2])
            print("직급 : ", data[3])
            print("성별 : ", data[4])
        else:
            print("로그인 실패 : 입력자료 확인하세요")
    except Exception as e:
        print('에러:', e)
    finally:
        if conn:
            conn.close()
```
> 📍 db3maria.py 26~77행 (전체) / 입력 검증 32~36행 / 쿼리 49~56행 / 실행 59행 / 결과 처리 62~72행 / finally 75~77행

### 🔨 오늘의 삽질

처음에는 `format()`으로 SQL을 만드는 코드(38~46행, 주석 처리된 부분)를 먼저 짰는데, 이름처럼 **문자열인 값은 따옴표가 필요한데 빠져서** 쿼리가 에러가 났습니다. 그리고 그 방식 자체가 05번에서 배운 SQL Injection에 그대로 노출된다는 걸 깨닫고, `%s` binding으로 갈아엎었어요. 에러가 나서 알게 된 거지만, 덕분에 "왜 바인딩을 써야 하는가"를 코드로 증명한 셈입니다.

그리고 `conn = None`을 먼저 두고 `finally`에서 `if conn:`으로 닫는 패턴도 배웠어요. 접속 자체가 실패하면 `conn`이 만들어지지도 않아서, 바로 `conn.close()`를 부르면 또 다른 에러가 나기 때문입니다.

**🐸 느낀 점**: 입력 → 검증 → 쿼리 → 결과 판단 → 출력이라는 흐름을 처음부터 끝까지 직접 만들어보니, "내가 지금 백엔드의 가장 작은 단위를 만들었구나" 싶었습니다. 이 로그인 로직에 웹 화면만 얹으면 실제 서비스의 로그인과 똑같은 구조잖아요. WEEK02에서 배운 함수·예외처리, WEEK04의 JOIN, 이번 주의 연동이 한 파일에 다 모인 느낌이라 뿌듯했습니다 🐸

---

## 07. ERD 그려보기 — vuerd로 테이블 관계 시각화

코드로만 보던 테이블 관계를 ERD 툴(vuerd)로 직접 그려봤습니다. 실습 DB(`test`)의 세 테이블이에요. 실제 실습 테이블보다 컬럼을 줄여서, 관계를 보여주는 데 필요한 것만 담았습니다.

| 테이블 | 컬럼 | 키 / 제약 |
|---|---|---|
| `buser` (부서정보) | buserno INT | PK, NOT NULL |
| | busername VARCHAR(10) | |
| | busertel VARCHAR(15) | |
| `jikwon` (직원) | jikwonno INT | PK, NOT NULL |
| | jikwonname VARCHAR(10) | NOT NULL |
| | jikwonpay INT | |
| | busernum INT | FK, NOT NULL |
| | jikwongen VARCHAR(10) | |
| `gogek` (고객) | gogekno INT | PK, NOT NULL |
| | gogekname VARCHAR(10) | NOT NULL |
| | gogektel VARCHAR(15) | |
| | gogekdamsano INT | FK, NOT NULL |

| 관계 | 연결 컬럼 (FK → PK) | ERD 표기 |
|---|---|---|
| `buser` — `jikwon` | `jikwon.busernum` → `buser.buserno` | 부서 쪽 0..1, 직원 쪽 0..N |
| `jikwon` — `gogek` | `gogek.gogekdamsano` → `jikwon.jikwonno` | 직원 쪽 0..1, 고객 쪽 1..N |

두 관계 모두 **비식별 관계**로 그렸어요. FK가 자식 테이블의 PK에 포함되지 않고, 일반 컬럼으로 부모를 참조하는 형태입니다.

> 📍 db.vuerd.json (ERD 설계 파일): 테이블 정의 `tableEntities`, 컬럼 `tableColumnEntities`, 관계 `relationshipEntities`

**🐸 느낀 점**: WEEK03에서 FOREIGN KEY를 걸 때는 "부모-자식"이 머릿속에만 있었는데, ERD로 선을 그어놓고 보니 buser → jikwon → gogek으로 이어지는 구조가 한눈에 들어왔어요. 그림으로 먼저 설계하고 나서 SQL을 짜는 순서가 왜 실무에서 중요한지 알 것 같았습니다. 그리고 ERD에서는 `busernum`을 NOT NULL로 그렸는데, WEEK04 JOIN 실습에서는 소속 없는 직원을 만들려고 `ALTER TABLE jikwon MODIFY busernum INT NULL`로 바꿨던 게 떠올랐어요. 설계도와 실제 테이블이 이렇게 달라질 수 있다는 것도 알게 됐습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| `connect → cursor → execute → commit → close` 흐름을 설명할 수 있다 | 🟢 |
| SQLite와 MariaDB 연동 코드의 차이를 구분할 수 있다 | 🟢 |
| 연결 정보를 json / .env로 분리해서 읽을 수 있다 | 🟢 |
| SQL Injection이 왜 위험한지, binding으로 어떻게 막는지 설명할 수 있다 | 🟢 |
| `try / except / finally`로 `rollback()`, `close()`를 안전하게 처리할 수 있다 | 🟡 |
| JOIN 쿼리를 Python에서 실행해 결과를 가공할 수 있다 | 🟡 |
| ERD를 보고 테이블 관계를 설명할 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

AI 모델은 결국 데이터가 있어야 돌아가고, 그 데이터는 대부분 DB에서 나옵니다. 이번 주에 만든 "Python이 DB에서 데이터를 읽어오는 구조"가 곧 AI 파이프라인의 맨 앞단(데이터 로딩)이라고 생각해요. 게다가 방산 데이터는 접근 통제와 보안이 생명이라서, 연결 정보 분리(`.env`)와 SQL Injection 방어(parameter binding)는 선택이 아니라 기본기라는 걸 이번 주에 확실히 배웠습니다. 읽어온 결과를 `pandas`로 넘기면 바로 분석·학습용 데이터가 되니, 다음 단계가 기대되네요.

## NEXT

Python이 DB 서버에 접속하는 걸 해봤으니, 이제 그 "접속"의 바닥에 있는 Network와 Socket 통신을 직접 만들어보려 합니다. 🐸
