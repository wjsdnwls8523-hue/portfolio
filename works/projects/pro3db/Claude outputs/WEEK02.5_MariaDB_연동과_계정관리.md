# WEEK 02.5 — SQL 진짜 시작 전에: 계정 관리와 HeidiSQL 연동

안녕하세요, 개구리연구소장 피터입니다 🐸

WEEK03부터 본격적으로 테이블을 설계하고 데이터를 조회하는 이야기를 하기 전에, 그보다 먼저 배운 내용을 짚고 넘어가려고 합니다. "MariaDB를 실제로 어떻게 내 컴퓨터에 연결해서 쓰는가"에 대한 이야기예요. 계정을 만들고, 권한을 나눠주고, 데이터 타입을 고르고, HeidiSQL이라는 도구로 접속하는 법까지 — WEEK03~05에서 다룬 `jikwon`, `gogek` 같은 실습 테이블을 만지기 전에 먼저 이 "환경"부터 갖춰야 했더라고요. 그래서 이 글은 WEEK 번호를 붙이지 않고 WEEK02와 WEEK03 사이, 02.5로 끼워 넣습니다.

## 이번에 다룬 것들

- `CREATE USER`로 계정 만들기, host를 `%` / `localhost` / 특정 IP로 구분해서 지정하기
- `GRANT` / `REVOKE`로 권한을 부여하고 회수하기 (서버 전체 / DB 전체 / 특정 테이블 단위)
- `SHOW GRANTS`로 내 계정이 가진 권한 확인하기
- `ALTER USER`로 비밀번호 변경하기, `DROP USER`로 계정 삭제하기
- `FLUSH PRIVILEGES`가 왜 필요했고 왜 요즘은 대부분 필요 없는지 이해하기
- CHAR vs VARCHAR, INT 계열, DECIMAL/FLOAT/DOUBLE, DATE/TIME/DATETIME/TIMESTAMP 같은 데이터 타입 구분하기
- 한글이 깨질 때 CHARSET을 UTF8로 맞춰서 해결하기
- HeidiSQL로 MariaDB에 GUI로 접속해서 실습 환경 만들기
- MariaDB와 MySQL이 왜 문법이 비슷한지(MariaDB가 MySQL의 fork라는 것) 이해하기

---

## 01. 계정 만들기 — CREATE USER와 host 개념

MariaDB는 기본적으로 `root` 계정이 `localhost`로만 생성되기 때문에, 외부에서 접속하려면 계정을 만들 때 host를 어디까지 허용할지 직접 정해줘야 한다는 걸 처음 알았습니다.

```sql
CREATE USER '사용자이름'@'접속위치' IDENTIFIED BY '비밀번호';

CREATE USER 'testuser'@'%' IDENTIFIED BY '1234';         -- 어디서든 접속 가능(원격 포함)
CREATE USER 'testuser'@'localhost' IDENTIFIED BY '1234'; -- 현재 컴퓨터에서만 접속 가능
CREATE USER 'appuser'@'192.168.0.10' IDENTIFIED BY '1234'; -- 특정 IP에서만 접속 가능
```

| 접속위치(host) | 의미 |
|---|---|
| `%` | 모든 호스트 허용 (실습할 땐 이걸 권장받음) |
| `localhost` | 지금 이 컴퓨터에서만 접속 가능 |
| 특정 IP (예: `192.168.0.10`) | 그 IP를 가진 컴퓨터에서만 접속 가능 |

**🐸 느낀 점**: 같은 이름의 계정이라도 host가 다르면 완전히 별개의 계정 취급을 받는다는 게 신기했어요. `'testuser'@'%'`와 `'testuser'@'localhost'`가 사실상 다른 사람인 셈이더라고요. 그동안 "계정 = 아이디+비밀번호"라고만 생각했는데, 여기에 "어디서 접속하느냐"까지가 계정을 구성하는 조건이라는 걸 새로 배웠습니다.

---

## 02. 권한 부여와 회수 — GRANT / REVOKE

계정을 만들었다고 바로 뭐든 할 수 있는 건 아니고, 권한을 따로 줘야 한다는 게 이번 실습의 핵심이었습니다.

```sql
GRANT ALL PRIVILEGES ON *.* TO 'testuser'@'%';              -- 서버 전체 모든 권한
GRANT SELECT, INSERT ON mydb.* TO 'testuser'@'%';           -- 특정 DB 전체
GRANT SELECT ON mydb.abctab TO 'testuser'@'%';              -- 특정 테이블만

REVOKE INSERT ON mydb.* FROM 'testuser'@'%';                -- 특정 권한만 회수
REVOKE ALL PRIVILEGES ON mydb.* FROM 'testuser'@'%';        -- 해당 DB의 모든 권한 회수
```

| 권한 범위 | 문법 예시 | 실무에서 쓰는 느낌 |
|---|---|---|
| 서버 전체 | `GRANT SELECT ON *.* TO 'user'@'%';` | 관리자급 계정에게만 부여 |
| 데이터베이스 전체 | `GRANT SELECT ON mydb.* TO 'user'@'%';` | 특정 프로젝트를 담당하는 개발자 계정 |
| 특정 테이블 | `GRANT SELECT ON mydb.abctab TO 'user'@'%';` | 조회 전용 계정, 외부 연동 계정 등 최소 권한만 필요할 때 |

**🐸 느낀 점**: "권한을 최대한 좁게 준다"는 원칙이 여기서부터 시작된다는 걸 느꼈어요. 처음엔 그냥 편하게 `ALL PRIVILEGES`로 다 열어주고 싶은 유혹이 드는데, 실무에서는 딱 필요한 테이블에 필요한 동작(SELECT/INSERT 등)만 허용하는 게 맞겠다는 감이 왔습니다. Python에서 함수에 필요한 매개변수만 넘기는 것과 비슷한 "최소 권한 원칙"이라는 생각이 들었어요.

---

## 03. 권한 확인, 비밀번호 변경, 계정 삭제

```sql
SHOW GRANTS FOR 'testuser'@'%';              -- 내 권한 확인

ALTER USER 'testuser'@'%' IDENTIFIED BY '123456'; -- 비밀번호 변경

DROP USER 'testuser'@'%';                    -- 계정 삭제
SELECT User, Host FROM mysql.user;           -- 전체 계정 목록 확인
SELECT CURRENT_USER();                       -- 현재 접속 중인 계정 확인
```

`FLUSH PRIVILEGES;`도 함께 배웠는데, 원래는 권한 테이블(`user`, `db`, `tables_priv` 등)을 직접 SQL로 수정했을 때 메모리에 캐시된 권한 정보를 새로고침해주는 명령이라고 합니다. 다만 MariaDB 10.x 이상에서는 `CREATE USER`, `GRANT`, `REVOKE`, `SET PASSWORD` 명령을 쓰면 자동으로 권한이 반영되기 때문에, 요즘은 시스템 테이블을 직접 손댄 경우가 아니면 거의 쓸 일이 없다고 정리했습니다.

**🐸 느낀 점**: `FLUSH PRIVILEGES`를 배울 때 "예전엔 꼭 필요했는데 지금은 대부분 필요 없다"는 설명이 재밌었어요. 문법 하나에도 버전별로 관례가 바뀐다는 걸 알게 되니, 앞으로 새로운 명령을 배울 때 "이게 지금도 유효한 방식인가"를 한 번씩 의심해보는 습관이 생길 것 같습니다.

---

## 04. 데이터 타입 정리 — 뭘 골라야 할지 헷갈렸던 것들

### 문자형: CHAR vs VARCHAR

| 타입 | 길이 방식 | 특징 |
|---|---|---|
| `CHAR(n)` | 고정 길이 (최대 255byte) | 짧은 데이터를 넣어도 나머지 공간이 채워짐 |
| `VARCHAR(n)` | 가변 길이 (최대 65535byte) | 실제 입력한 길이만큼만 저장, 남는 공간을 채우지 않음 |

### 숫자형: 정수 계열과 소수 계열

INT 계열은 `TINYINT`(1byte) → `SMALLINT`(2byte) → `MEDIUMINT`(3byte) → `INT`(4byte) → `BIGINT`(8byte) 순으로 저장 공간과 표현 범위가 커집니다. 소수는 정확한 값이 필요하면 `DECIMAL(길이,소수)`, 근사값이어도 괜찮으면 `FLOAT`/`DOUBLE`을 쓴다고 배웠습니다.

### 날짜형: DATETIME vs TIMESTAMP

가장 헷갈렸던 부분이라 표로 정리했습니다.

| 구분 | DATETIME | TIMESTAMP |
|---|---|---|
| 저장 내용 | 입력한 날짜/시간 그대로 | 특정 시점 기준으로 저장 |
| Time Zone 영향 | 거의 없음 | 세션 Time Zone에 따라 변환됨 |
| 저장 가능 범위 | 매우 넓음 | 상대적으로 좁음 |
| 대표 용도 | 생일, 예약일, 일정 | 생성시간, 수정시간, 로그시간 |

**🐸 느낀 점**: "예약/일정은 DATETIME, 생성일/수정일은 TIMESTAMP"라는 기준으로 외우니 실전에서 헷갈릴 일이 줄어들 것 같아요. 지금까지 그냥 "날짜 넣는 칸이니까 아무거나 쓰면 되겠지"라고 생각했는데, Time Zone 처리 방식이 다르다는 걸 알고 나니 나중에 서버 시간이 꼬이는 버그를 만났을 때 "혹시 TIMESTAMP를 잘못 골랐나?"부터 의심해볼 수 있을 것 같습니다.

---

### 🔨 오늘의 삽질: 한글이 깨졌다

테이블을 만들 때 `charset=utf8`을 안 붙였더니 한글 데이터가 깨지는 문제를 겪었습니다.

```sql
-- 처음부터 charset을 지정해서 테이블 생성
CREATE TABLE sangdata(code int primary key, sang varchar(20)) charset=utf8;

-- 이미 만든 테이블이 깨진 경우: 구조를 나중에 변경
ALTER TABLE sangdata CONVERT TO CHARSET UTF8;
```

**🐸 느낀 점**: 코드 문법은 다 맞는데 결과만 이상하게 나올 때가 제일 당황스러운데, 이게 딱 그런 경우였어요. `CREATE TABLE` 단계에서 `charset=utf8`을 안 챙기면 나중에 데이터가 다 들어간 뒤에도 문제가 생긴다는 걸 알고 나서는, 이제 테이블을 만들 때마다 습관처럼 charset부터 확인하게 됐습니다.

---

## 05. HeidiSQL로 실제 접속해보기

이번 실습은 HeidiSQL이라는 무료 DB 관리 툴로 MariaDB에 접속해서 진행했습니다. 원래는 MySQL, MSSQL을 대상으로 만들어진 툴이지만 MariaDB도 문제없이 접속할 수 있고, 접속할 때 네트워크 유형만 MySQL로 두면 됩니다.

터미널로 직접 접속하는 방법도 함께 배웠습니다.

```
mariadb -uroot -p 데이터베이스명
Enter password: 암호입력

use mydb;
status   -- 현재 접속 상태 확인
```

**🐸 느낀 점**: 지금까지는 코드 에디터에서 코드를 짜는 게 익숙했는데, HeidiSQL 같은 GUI 툴로 테이블 구조와 데이터를 눈으로 직접 보면서 작업하니 SQL 문법이 실제로 뭘 만들어내는지 훨씬 직관적으로 와닿았어요. 명령어로만 배웠으면 추상적이었을 개념(테이블, 컬럼, 데이터 타입)이 화면에 표 형태로 보이니까 이해가 빨라졌습니다.

---

## 06. 참고: MariaDB와 MySQL, 그리고 Java 연동

MariaDB는 MySQL에서 fork(분기)해서 만들어진 데이터베이스라서 문법이 거의 비슷하다고 배웠습니다. 대신 개발 커뮤니티가 더 개방적이고, 보안 패치가 더 빠르고 투명하게 나온다는 차이가 있다고 합니다.

Java에서 JDBC로 연동하는 방법도 이론으로 짚었습니다 (이번 실습은 HeidiSQL로 진행했지만, 나중에 애플리케이션 코드에서 직접 연동할 때를 대비한 참고 내용입니다).

```java
Class.forName("org.mariadb.jdbc.Driver");
String url = "jdbc:mariadb://localhost:port번호/DB명";
conn = DriverManager.getConnection(url, username, password);
```

**🐸 느낀 점**: HeidiSQL로는 버튼 몇 번이면 끝나는 접속이, 코드로 하려면 드라이버를 로딩하고 URL을 조립하고 연결 객체를 받아오는 절차가 필요하다는 걸 보면서, "GUI 툴이 대신 해주던 일이 사실 이만큼의 코드였구나"를 깨달았습니다. 나중에 Python이나 Java로 직접 DB에 연결하는 코드를 짤 때 이 구조(드라이버 → URL → 연결)를 그대로 떠올리면 될 것 같습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| host(`%`/`localhost`/IP)에 따라 계정 접속 범위가 어떻게 달라지는지 설명할 수 있다 | 🟢 |
| GRANT/REVOKE로 권한 범위를 서버/DB/테이블 단위로 조절할 수 있다 | 🟢 |
| CHAR와 VARCHAR, DATETIME과 TIMESTAMP의 차이를 설명할 수 있다 | 🟢 |
| HeidiSQL로 MariaDB에 접속해서 기본 조작을 할 수 있다 | 🟢 |
| 코드로 DB에 연결하는 절차(드라이버/URL/연결객체)를 설명할 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

계정마다 host와 권한을 세밀하게 나눠서 관리하는 이 감각은, 결국 "누가 어떤 데이터에 접근할 수 있는가"를 통제하는 보안의 기본기라는 생각이 들었습니다. 방산 데이터는 민감도가 높은 만큼 접근 권한 관리가 특히 중요할 텐데, 오늘 배운 최소 권한 원칙(딱 필요한 테이블에 딱 필요한 동작만 허용)이 그 출발점이 될 것 같습니다.

## NEXT

이제 진짜 환경이 갖춰졌으니, 다음 글부터는 WEEK03 — 본격적으로 테이블을 설계하고 Constraint를 거는 이야기로 이어집니다. 🐸
