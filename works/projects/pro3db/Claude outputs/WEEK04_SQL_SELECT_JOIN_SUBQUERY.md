> ⚠️ **이 문서의 `📍 원본 줄 번호` 표시는 정리용 참고 메모입니다.**
> 네이버 블로그에 올릴 때는 지우고 올리세요. 원본 SQL 파일에서 코드 위치를 빠르게 찾기 위한 개인용 태그입니다.

---

# WEEK 04 — SELECT의 모든 것: 조건, 함수, JOIN, SUBQUERY

안녕하세요, 개구리연구소장 피터입니다 🐸

WEEK03에서 Table을 안전하게 설계하는 법을 배웠다면, 이번 주는 그 Table에서 원하는 데이터를 정확하게 뽑아내는 방법을 배웠습니다. `SELECT` 한 줄이 이렇게까지 다양하게 확장될 수 있다는 걸 이번 주에 제대로 느꼈어요. 조건을 좁히고, 함수로 값을 가공하고, 여러 테이블을 엮고, 심지어 쿼리 안에 쿼리를 넣는 것까지 — SQL로 "질문하는 법"을 한 주 내내 배운 느낌입니다.

## 이번 주에 다룬 것들

- SELECT 기본 문법: projection(열 선택) / selection(행 선택) 구분
- 별칭(alias), `ORDER BY`, `DISTINCT`로 결과 다듬기
- 비교 연산자, `BETWEEN`, `IN`, `LIKE` 와일드카드, `IS NULL`
- 문자/숫자/날짜 관련 내장함수 (`SUBSTR`, `ROUND`, `DATE_FORMAT` 등)
- `NOW()`와 `SYSDATE()`의 미묘한 차이
- `RANK()` / `DENSE_RANK()` 윈도우 함수로 순위 매기기
- `NVL`, `NVL2`, `NULLIF`로 NULL 값 처리하기
- `CASE`, `IF`로 조건별 결과값 만들기
- 집계함수 + `GROUP BY` + `HAVING`으로 그룹별 통계 내기
- `CROSS` / `SELF` / `EQUI` / `NON-EQUI` JOIN
- `LEFT` / `RIGHT` / `FULL OUTER` JOIN과 `UNION`
- `SUBQUERY` (단일행/다중행/`ANY`/`ALL`/`EXISTS`/상관 서브쿼리/`FROM`절/`HAVING`절)

---

## 00. 실습용 테이블 준비

이번 주 실습은 회사 데이터베이스를 흉내 낸 4개 테이블(`sangdata`, `buser`, `jikwon`, `gogek`)로 진행했습니다. 특히 `jikwon`(직원)과 `gogek`(고객)은 FOREIGN KEY로 연결되어 있어서, 뒤에 나오는 JOIN·SUBQUERY 실습의 기본 무대가 됐습니다.

```sql
create table buser(
buserno int primary key,
busername varchar(10) not null,
buserloc varchar(10),
busertel varchar(15));

create table jikwon(
jikwonno int primary key,
jikwonname varchar(10) not null,
busernum int not null,
jikwonjik varchar(10) default '사원',
jikwonpay int,
jikwonibsail date,
jikwongen varchar(4),
jikwonrating char(3),
CONSTRAINT ck_jikwongen check(jikwongen='남' or jikwongen='여'));

create table gogek(
gogekno int primary key,
gogekname varchar(10) not null,
gogektel varchar(20),
gogekjumin char(14),
gogekdamsano int,
CONSTRAINT FK_gogekdamsano foreign key(gogekdamsano) references jikwon(jikwonno));
```
> 📍 원본 줄 번호: sangdata 326행 / buser 334~338행 / jikwon 346~355행 / gogek 389~395행 (데이터 INSERT는 340~412행)

**🐸 느낀 점**: WEEK03에서 배운 `DEFAULT`, `CHECK`, `FOREIGN KEY`가 여기서 바로 실전에 쓰이는 걸 보면서 "아 이래서 지난주에 그걸 배웠구나" 싶었습니다. 배운 걸 바로 다음 주에 써먹으니 복습이 저절로 되는 느낌이었어요.

---

## 01. SELECT 기본 — projection과 selection

```sql
SELECT *FROM jikwon;                                  -- 모든 행, 모든 열
SELECT jikwonno,jikwonname,jikwonpay FROM jikwon;     -- 일부 컬럼만 (projection)
SELECT jikwonno as 사번, jikwonname 직원명 FROM jikwon; -- 별칭(alias) 부여

SELECT *FROM jikwon ORDER BY jikwonpay ASC;           -- 오름차순 정렬
SELECT DISTINCT jikwonjik FROM jikwon;                -- 중복 제거
```
> 📍 원본 줄 번호: 전체 조회 431행 / 컬럼 선택 432행 / alias 434행 / ORDER BY 446행 / DISTINCT 454행

**🐸 느낀 점**: "행 단위로 좁히는 게 selection, 열 단위로 좁히는 게 projection"이라는 용어 구분이 처음엔 낯설었는데, 이후 WHERE절과 컬럼 목록을 각각 다룰 때 이 구분이 계속 머릿속에서 기준점 역할을 해줬습니다.

---

## 02. 조건 연산자 — 원하는 행만 골라내기

```sql
SELECT *FROM jikwon WHERE jikwonno BETWEEN 5 AND 10;
SELECT *FROM jikwon WHERE jikwonjik IN ('대리','과장','부장');
SELECT *FROM jikwon WHERE jikwonname LIKE '이%';   -- '이'로 시작
SELECT *FROM jikwon WHERE jikwonpay IS NULL;       -- NULL은 반드시 IS와 함께
```
> 📍 원본 줄 번호: BETWEEN 471행 / IN 486행 / LIKE 490행 / IS NULL 514행

LIKE의 와일드카드가 헷갈려서 표로 정리했습니다.

| 기호 | 의미 | 예시 | 결과 |
|---|---|---|---|
| `%` | 0개 이상의 아무 문자열 | `'이%'` | '이'로 시작하는 모든 이름 |
| `%` (양쪽) | 특정 문자 포함 | `'%순%'` | 가운데 '순'이 들어간 이름 |
| `_` | 정확히 한 글자 | `'__'` | 정확히 두 글자인 이름 |
| `_` + `%` 조합 | 길이+패턴 동시 제한 | `'이_라'` | '이OO라' 형태의 세 글자 이름 |

**🐸 느낀 점**: `WHERE jikwonpay=NULL`을 썼다가 아무 결과도 안 나와서 한참 헤맸어요(490~514행 근처 실습). NULL은 "값이 없다"는 상태라서 `=`로 비교가 안 되고 반드시 `IS NULL`을 써야 한다는 걸 직접 에러(정확히는 '빈 결과')를 보고서야 체감했습니다. Python에서 `None == None`이 아니라 `is None`을 쓰는 것과 똑같은 원리라서 반갑기도 했어요.

---

## 03. 내장함수 — 문자, 숫자, 날짜 가공하기

```sql
-- 문자 함수
SELECT SUBSTR('Hello world', -3,3);          -- 뒤에서 3글자
SELECT REPLACE('011.1234.5678','.','-');     -- 문자열 치환

-- 숫자 함수
SELECT ROUND(12.3456,1), CEIL(12.3456), FLOOR(12.5678);

-- 날짜 함수
SELECT DATE_ADD(NOW(),INTERVAL 5 DAY);
SELECT DATE_FORMAT(NOW(), '%Y년%m월%d일');

-- 순위 함수
SELECT jikwonno,jikwonname,jikwonpay,
rank() OVER(ORDER BY jikwonpay DESC),
dense_rank() OVER(ORDER BY jikwonpay)
FROM jikwon WHERE jikwonpay IS NOT NULL;
```
> 📍 원본 줄 번호: SUBSTR 560행 / REPLACE 564행 / ROUND/CEIL/FLOOR 577~578행 / DATE_ADD 594행 / DATE_FORMAT 601행 / RANK 611~614행

날짜 함수 중 `NOW()`와 `SYSDATE()`가 비슷해 보이지만 동작이 달라서 표로 정리했습니다.

| 함수 | 호출 시점 값 반환 | 한 SQL문 안에서 여러 번 호출 시 |
|---|---|---|
| `NOW()` | 문장이 시작될 때의 시간으로 고정 | 항상 같은 값 반환 |
| `SYSDATE()` | 실제로 그 함수가 실행되는 시점 | 중간에 `SLEEP` 등이 있으면 다른 값 반환 |

> 📍 원본 줄 번호: 288~291행, 590행

**🐸 느낀 점**: `SELECT NOW(), SLEEP(2), NOW();`와 `SELECT SYSDATE(), SLEEP(2), SYSDATE();`를 나란히 돌려보고서야 차이가 눈에 들어왔어요. 이론만 읽었으면 "그냥 둘 다 현재시간 아닌가?" 하고 넘어갔을 텐데, 직접 실행해서 값이 다르게 나오는 걸 본 게 훨씬 기억에 남습니다. `RANK()`와 `DENSE_RANK()`의 차이(동점 처리 방식)도 마찬가지로 값을 직접 비교하면서 이해했습니다.

---

## 04. NULL 처리와 조건 표현식

```sql
-- nvl(value1, value2) : value1이 null이면 value2
SELECT jikwonname,nvl(jikwonjik,'임시직'),nvl(jikwonpay,0) FROM jikwon;

-- nvl2(value1, value2, value3) : null이면 value3, 아니면 value2
SELECT jikwonname,NVL2(jikwonjik, '정규직','임시직') AS jik FROM jikwon;

-- nullif(value1, value2) : 값이 같으면 null, 다르면 value1
SELECT NULLIF(LENGTH('abcd'), LENGTH('123')); -- 4
SELECT NULLIF(LENGTH('abc'), LENGTH('123'));  -- null

-- CASE 표현식
SELECT jikwonname,jikwonpay,
case when jikwonpay >= 7000 then '고액연봉'
when jikwonpay >= 5000 then '보통연봉'
ELSE '낮은연봉'
END AS result
FROM jikwon;

-- IF 표현식
SELECT jikwonname, if(TRUNCATE(jikwonpay / 1000,0) >= 5, 'good', 'normal') AS result
FROM jikwon;
```
> 📍 원본 줄 번호: NVL 629행 / NVL2 632~634행 / NULLIF 637~638행 / CASE 667~672행 / IF 675~677행

| 함수 | 인자 개수 | 동작 |
|---|---|---|
| `NVL(a, b)` | 2개 | a가 NULL이면 b, 아니면 a |
| `NVL2(a, b, c)` | 3개 | a가 NULL이 아니면 b, NULL이면 c |
| `NULLIF(a, b)` | 2개 | a와 b가 같으면 NULL, 다르면 a |

**🐸 느낀 점**: 셋 다 "NULL과 관련된 조건 처리"라는 공통점 때문에 처음엔 뭉뚱그려 헷갈렸는데, "NVL은 NULL을 채워주는 함수, NVL2는 NULL 여부에 따라 아예 다른 두 값을 골라주는 함수, NULLIF는 반대로 조건이 맞으면 일부러 NULL을 만드는 함수"로 역할을 나눠서 외우니 정리가 됐습니다. 근무년수·특별수당을 CASE로 계산하는 연습 문제들(679~753행)을 풀면서는 Python의 if-elif-else 체인을 SQL 문법으로 옮기는 감각을 익혔습니다.

---

## 05. 집계함수 + GROUP BY + HAVING

```sql
SELECT SUM(jikwonpay), AVG(jikwonpay) FROM jikwon;

-- 부서별 연봉합 - 연봉합이 35000 이상인 부서만
SELECT busernum, SUM(jikwonpay) FROM jikwon
GROUP BY busernum HAVING SUM(jikwonpay) >= 35000;
```
> 📍 원본 줄 번호: 집계함수 758행 / GROUP BY + HAVING 790행

`WHERE`와 `HAVING`이 둘 다 "조건을 거는" 절이라 헷갈려서 표로 정리했습니다.

| 구분 | WHERE | HAVING |
|---|---|---|
| 적용 시점 | GROUP BY 이전, 개별 행에 적용 | GROUP BY 이후, 그룹 결과에 적용 |
| 집계함수 사용 | 불가 (`SUM`, `COUNT` 등 못 씀) | 가능 |
| 실행 순서 | 먼저 | 나중 |

**🐸 느낀 점**: `WHERE busersum ...`처럼 집계 결과에 `WHERE`를 걸려다 에러가 났던 예제(797행)를 보고서야 "아 `GROUP BY`로 묶은 결과에 조건을 걸고 싶으면 `HAVING`을 써야 하는구나"가 확실해졌어요. 부서별/직급별로 조건을 바꿔가며 푼 연습 문제 7개(801~840행)가 이 개념을 완전히 체화시켜준 느낌입니다.

---

## 06. JOIN — 여러 테이블 엮어서 조회하기

```sql
-- CROSS JOIN: 모든 조합
SELECT j.jikwonname,b.busername FROM jikwon AS j CROSS JOIN buser AS b;

-- SELF JOIN: 같은 테이블을 별명으로 구분해서 연결
SELECT a.jikwonname, b.jikwonname FROM jikwon a, jikwon b;

-- EQUI JOIN: '=' 조건으로 연결
SELECT jikwonname, busername FROM jikwon,buser
WHERE jikwon.busernum=buser.buserno;

-- LEFT OUTER JOIN: 왼쪽 테이블 기준으로 모두 출력
SELECT * FROM jikwon LEFT OUTER JOIN buser ON jikwon.busernum = buser.buserno;

-- UNION으로 LEFT + RIGHT를 합쳐 FULL OUTER JOIN 흉내내기 (MariaDB는 FULL OUTER JOIN 미지원)
SELECT * FROM jikwon LEFT OUTER JOIN buser ON jikwon.busernum = buser.buserno
UNION
SELECT * FROM jikwon RIGHT OUTER JOIN buser ON jikwon.busernum = buser.buserno;
```
> 📍 원본 줄 번호: CROSS JOIN 864행 / SELF JOIN 867행 / EQUI JOIN 870~871행 / NON-EQUI JOIN(paygrade) 874~887행 / LEFT OUTER JOIN 926행 / RIGHT OUTER JOIN 935행 / FULL OUTER JOIN(UNION) 943~946행

| JOIN 종류 | 연결 조건 | 특징 |
|---|---|---|
| CROSS JOIN | 없음(모든 조합) | 결과 행수 = 왼쪽 × 오른쪽 |
| SELF JOIN | 같은 테이블끼리 | 별칭으로 서로 다른 테이블처럼 취급 |
| EQUI JOIN | `=` 사용 | 가장 흔한 형태, 보통 PK-FK 매칭 |
| NON-EQUI JOIN | `=` 이외 관계연산자 | 값이 특정 범위에 속하는지 연결 (예: 연봉 등급표) |
| INNER JOIN | 양쪽 다 매칭되는 것만 | 교집합 |
| LEFT OUTER JOIN | 왼쪽 테이블은 전부 | 오른쪽에 없으면 NULL |
| RIGHT OUTER JOIN | 오른쪽 테이블은 전부 | 왼쪽에 없으면 NULL |
| FULL OUTER JOIN | 양쪽 다 전부 | MariaDB는 미지원 → LEFT + UNION + RIGHT로 대체 |

**🐸 느낀 점**: JOIN 종류가 이렇게 많다는 걸 처음 보고 살짝 압도됐는데, "결국 다 같은 두 테이블을 어떤 조건으로, 어느 쪽 기준으로 붙이느냐의 차이"라는 걸 깨닫고 나니 정리가 쉬워졌어요. 특히 MariaDB가 `FULL OUTER JOIN`을 지원하지 않아서 `LEFT OUTER JOIN`과 `RIGHT OUTER JOIN`을 `UNION`으로 합쳐야 한다는 부분(943~946행)이 인상 깊었습니다 — 이론과 실제 DBMS 지원 여부가 다를 수 있다는 걸 처음 체감한 순간이었어요. 직원별 담당 고객 수를 세는 실습 문제(978~1095행)를 풀면서 JOIN + GROUP BY 조합이 실무에서 얼마나 자주 쓰일지 감이 왔습니다.

---

## 07. SUBQUERY — 쿼리 안에 쿼리 넣기

```sql
-- 단일행 subquery: IN
SELECT * FROM jikwon WHERE jikwonno IN(SELECT DISTINCT(gogekdamsano) FROM gogek);

-- FROM절 subquery: 부서별 최고 연봉 정보를 서브쿼리로 만들고 그걸 다시 조회
SELECT jikwonname, jikwonpay FROM jikwon,
(SELECT busernum, MAX(jikwonpay) maxpay FROM jikwon GROUP BY busernum) b
WHERE jikwon.busernum=b.busernum AND jikwon.jikwonpay=b.maxpay;

-- HAVING절 subquery: 평균 연봉보다 높은 부서만
SELECT busernum, AVG(jikwonpay) FROM jikwon
GROUP BY busernum
HAVING AVG(jikwonpay) > (SELECT AVG(jikwonpay) FROM jikwon WHERE busernum=30);

-- 상관 서브쿼리: 바깥 쿼리의 현재 행 값을 안쪽 쿼리가 참조
SELECT jikwonno, jikwonname, busernum, jikwonpay FROM jikwon a
WHERE jikwonpay > (SELECT AVG(jikwonpay) FROM jikwon b WHERE a.busernum=b.busernum);

-- subquery로 테이블 생성
CREATE TABLE jik1 AS SELECT *FROM jikwon;           -- 데이터까지 복사
CREATE TABLE jik2 AS SELECT *FROM jikwon WHERE 1=0; -- 구조만 복사
```
> 📍 원본 줄 번호: 단일행 IN 1152행 / FROM절 subquery 1282~1290행 / HAVING절 subquery 1295~1299행 / 상관 서브쿼리 1306~1320행 / 테이블 생성 1323행, 1328행

| SUBQUERY 위치/형태 | 쓰는 곳 | 특징 |
|---|---|---|
| 단일행 서브쿼리 | `WHERE 컬럼 = (...)` | 결과가 값 하나여야 함 |
| 다중행 서브쿼리 | `WHERE 컬럼 IN (...)`, `ANY`, `ALL` | 결과가 여러 개여도 됨 |
| `EXISTS` | `WHERE EXISTS (...)` | 결과 존재 여부만 확인 |
| FROM절 서브쿼리 | `FROM (...) AS 별명` | 서브쿼리 결과를 임시 테이블처럼 사용 |
| HAVING절 서브쿼리 | `HAVING 집계 > (...)` | 그룹 결과를 다른 집계값과 비교 |
| 상관 서브쿼리 | `WHERE ... = (SELECT ... WHERE 바깥.컬럼 = 안쪽.컬럼)` | 바깥 쿼리의 각 행마다 안쪽 쿼리가 다시 실행됨 |

**🐸 느낀 점**: 처음엔 "쿼리 안에 쿼리를 또 넣는다"는 게 코드 안에 함수를 또 넣는 것처럼 자연스러웠는데, 상관 서브쿼리(1306~1320행)에서 안쪽 쿼리가 바깥 쿼리의 현재 행마다 매번 다시 실행된다는 개념은 새로웠습니다. 이게 Python에서 반복문 안에서 매번 다른 조건으로 함수를 호출하는 것과 비슷하다고 생각하니 이해가 빨라졌어요. `CREATE TABLE ... AS SELECT`로 서브쿼리 결과를 아예 새 테이블로 만들 수 있다는 것도 신기했습니다 — 조회 결과를 그대로 저장할 수 있다는 뜻이니까요.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| projection/selection을 구분해서 SELECT를 쓸 수 있다 | 🟢 |
| LIKE 와일드카드로 원하는 패턴을 검색할 수 있다 | 🟢 |
| NVL/NVL2/NULLIF를 상황에 맞게 골라 쓸 수 있다 | 🟢 |
| WHERE와 HAVING을 헷갈리지 않고 쓸 수 있다 | 🟢 |
| JOIN 종류별 차이를 설명할 수 있다 | 🟡 |
| 상관 서브쿼리의 동작 원리를 설명할 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

이번 주에 배운 JOIN과 SUBQUERY는 결국 "여기저기 흩어진 데이터를 하나의 질문에 맞게 모아오는 기술"이었습니다. 방산 AI 시스템에서도 장비 정보, 정비 이력, 운용 기록이 각각 다른 테이블에 나뉘어 있을 텐데, 이런 데이터를 JOIN으로 정확히 엮어내는 능력이 결국 AI 모델에 넣을 "제대로 된 학습 데이터셋"을 만드는 첫 단계라는 생각이 들었습니다.

## NEXT

다음 WEEK 05에서는 여러 작업을 하나로 묶는 `Transaction`, 복잡한 쿼리를 재사용 가능하게 만드는 `VIEW`, 그리고 로직 자체를 DB 안에 저장하는 `Stored Procedure`/`Function`까지 정리하겠습니다. 🐸
