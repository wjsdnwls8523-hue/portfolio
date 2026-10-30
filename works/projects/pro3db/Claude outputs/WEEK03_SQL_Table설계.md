> ⚠️ **이 문서에 있는 `📍 원본 줄 번호` 표시는 정리용 참고 메모입니다.**
> 네이버 블로그에 올릴 때는 이 표시들을 지우고 올리세요. 원본 SQL 파일에서 어떤 코드가 몇 번째 줄에 있는지 빠르게 찾기 편하라고 넣어둔 개인용 태그일 뿐, 실제 콘텐츠는 아닙니다.

---

# WEEK 03 — Table 설계의 기초: Constraint부터 Index, Alter Table까지

안녕하세요, 개구리연구소장 피터입니다 🐸

지난 WEEK 02.5에서 계정을 만들고 권한을 나눠주고, HeidiSQL로 MariaDB에 접속하는 것까지 환경을 다 갖췄으니 이제 진짜 시작입니다. Hyundai Rotem 방산 AI 부트캠프 3주 차, MariaDB로 진짜 회사에서 쓰는 데이터베이스를 처음부터 설계하는 법을 배웠어요. 이번 주는 그 첫 파트, "Table을 어떻게 잘 설계하는가"에 관한 이야기입니다.

Python이 "로직을 어떻게 짤까"의 문제였다면, SQL의 Table 설계는 "데이터가 애초에 잘못 들어올 수 없게 만드는 법"의 문제더라고요. WEEK 02.5에서 계정별로 권한 범위를 좁혀서 관리했던 것처럼, 이번엔 테이블 안에서도 Constraint(제약조건) 하나하나가 다 "이런 식으로 데이터가 더러워지지 않게 막아주는 안전장치"라는 걸 몸으로 느낀 한 주였습니다.

## 이번 주에 다룬 것들

- CRUD 기본기: `CREATE` / `INSERT` / `UPDATE` / `DELETE` / `TRUNCATE` / `DROP TABLE` 구분해서 쓰기
- Database Integrity(데이터베이스 무결성) 4가지 종류 이해하기 (Entity / Referential / Domain / User-Defined)
- PRIMARY KEY 제약조건 두 가지 방식으로 걸어보기 (컬럼 레벨 vs 테이블 레벨)
- CHECK 제약조건으로 입력값 범위 제한하기
- UNIQUE 제약조건으로 중복 값 막기
- FOREIGN KEY 걸고 `ON DELETE CASCADE` / `RESTRICT` / `SET NULL` 동작 차이 직접 확인하기
- `DEFAULT`, `AUTO_INCREMENT`로 초기값·자동 증가 설정하기
- INDEX 만들고 지우기, `EXPLAIN`으로 Full Table Scan 눈으로 확인하기
- `ALTER TABLE`로 테이블 이름/컬럼 이름/타입/삭제까지 구조 바꾸기
- 에러 메시지 읽고 "아 이 Constraint 때문에 막혔구나" 스스로 진단하기

---

## 01. CRUD 기본기 — `good` 테이블로 감 잡기

가장 먼저 손에 익힌 건 자료를 넣고, 고치고, 지우는 네 가지 기본 동작이었습니다. 특히 "지우는 방법"이 세 가지나 있는데 서로 완전히 다른 동작이라는 걸 처음 알았어요.

```sql
-- good table을 생성함
CREATE TABLE good(NO INT PRIMARY key, name VARCHAR(10) NOT NULL, tel VARCHAR(10),
inwon INT, addr TEXT);

-- 자료 추가
INSERT INTO good (no, name, tel, inwon, addr) VALUES(1, '인사과', '123-1234', 5, '삼성1동');

-- 자료 수정
UPDATE good SET inwon=100 WHERE NO=1;

-- 자료 삭제 (세 가지 방법)
DELETE FROM good WHERE NO=2;   -- 조건에 맞는 행만 삭제
TRUNCATE TABLE good;           -- 모든 행 삭제, 구조는 남음
DROP TABLE good;               -- 테이블 구조 자체를 삭제
```
> 📍 원본 줄 번호: CREATE 5행 / INSERT 16~20행 / UPDATE 35~37행 / DELETE 48행 / TRUNCATE 53행 / DROP 56행

세 삭제 명령이 헷갈려서 표로 정리했습니다.

| 명령어 | 삭제 단위 | WHERE 조건 | 테이블 구조 | 되돌리기(트랜잭션 내) |
|---|---|---|---|---|
| `DELETE` | 행(row) 단위 | 사용 가능 | 유지됨 | 가능 (ROLLBACK) |
| `TRUNCATE` | 테이블 전체 행 | 사용 불가 | 유지됨 | 사실상 어려움 |
| `DROP` | 테이블 자체 | 사용 불가 | 사라짐 | 불가능 |

**🐸 느낀 점**: "지운다"는 말이 이렇게 세 단계로 나뉠 줄 몰랐어요. `DROP`은 테이블이 아예 존재하지 않았던 것처럼 사라지고, `TRUNCATE`는 껍데기(구조)만 남기고, `DELETE`는 조건에 맞는 알맹이만 골라 뺀다는 느낌으로 이해하니까 이후에 나온 `ON DELETE CASCADE` 같은 개념도 훨씬 자연스럽게 들어왔습니다.

---

## 02. Database Integrity — 데이터가 더러워지지 않게 막는 4가지 규칙

Constraint를 배우기 전에 먼저 "왜 이런 게 필요한가"부터 짚고 넘어갔습니다. Database Integrity(데이터베이스 무결성)는 저장된 데이터가 정확하고 일관되게 유지되도록 만드는 핵심 규칙이라고 배웠어요.

> 📍 원본 줄 번호: 60~70행

| 무결성 종류 | 지키는 것 | 실제로 쓰는 도구 |
|---|---|---|
| Entity Integrity (개체 무결성) | 모든 테이블은 기본 키를 가져야 하고, 기본 키는 NULL·중복 불가 | `PRIMARY KEY` |
| Referential Integrity (참조 무결성) | 테이블 간의 관계 — 외래 키 값은 참조 테이블의 기본 키와 일치하거나 비어 있어야 함 | `FOREIGN KEY` |
| Domain Integrity (도메인 무결성) | 필드 값이 지정된 자료형·범위·조건에 맞아야 함 | `CHECK`, `UNIQUE`, 자료형 |
| User-Defined Integrity (사용자 정의 무결성) | 업무 규칙에 맞게 직접 만든 조건이나 트리거로 제한 | 직접 정의한 로직, Trigger |

**🐸 느낀 점**: 처음에는 이 네 가지가 그냥 용어 암기처럼 느껴졌는데, 뒤에서 PK/FK/CHECK/UNIQUE를 하나씩 실습하면서 "아, 이게 다 저 4개 분류 중 하나였구나"로 다시 연결이 되더라고요. 개념을 먼저 배우고 실습으로 확인하니까 훨씬 오래 남는다는 걸 느꼈습니다.

---

## 03. PRIMARY KEY / CHECK / UNIQUE — 컬럼에 직접 규칙 걸기

### PRIMARY KEY: 컬럼 레벨 vs 테이블 레벨

```sql
-- 방법1) 컬럼 레벨
CREATE TABLE aa(bun INT PRIMARY KEY, irum CHAR(10));

-- 방법2) 테이블 레벨
CREATE TABLE aa(bun INT, irum CHAR(10), CONSTRAINT aa_bum_pk PRIMARY KEY(bun));

ALTER TABLE aa DROP PRIMARY KEY; -- pk 제약조건 삭제
```
> 📍 원본 줄 번호: 컬럼 레벨 79행 / 테이블 레벨 93행 / PK 삭제 97~98행

### CHECK: 입력값 범위 제한

```sql
CREATE TABLE aa(bun INT, irum CHAR(10), nai INT CHECK(nai >=20));
INSERT INTO aa VALUES(1, 'tom', 25);   -- 정상
INSERT INTO aa VALUES(1, 'tom', 15);   -- 에러: CHECK 조건 불만족

ALTER TABLE aa ADD CONSTRAINT ck_name CHECK(irum IN('tom', 'john')); -- 나중에 CHECK 추가도 가능
```
> 📍 원본 줄 번호: 102, 104~105, 107행

### UNIQUE: 중복 값 막기

```sql
CREATE TABLE aa(bun INT, irum CHAR(10) UNIQUE);
INSERT INTO aa VALUES(1, 'john');
INSERT INTO aa VALUES(2, 'tom');
INSERT INTO aa VALUES(3, 'tom'); -- 에러: UNIQUE 중복 불가
```
> 📍 원본 줄 번호: 114~117행

### 🔨 오늘의 삽질

PK에 중복 값을 넣으려다 에러, NOT NULL 컬럼을 비워두려다 에러, CHECK 조건에 안 맞는 나이를 넣으려다 에러, UNIQUE 컬럼에 같은 이름을 넣으려다 에러... 이번 섹션은 사실상 "에러 메시지를 읽는 연습"이었습니다. 처음엔 에러가 뜨면 "뭐가 잘못됐지" 하고 당황했는데, 나중엔 에러 문구만 보고 "아 이건 PK 중복이네", "이건 CHECK 위반이네"를 구분할 수 있게 됐어요.

**🐸 느낀 점**: Constraint는 "규칙을 지키게 강제하는 장치"라는 걸 에러를 직접 띄워보면서 배우니까 훨씬 확실하게 이해됐습니다. 코드를 짤 때 방어적으로 조건문을 넣던 습관이랑 똑같은 원리인데, DB에서는 그걸 테이블 설계 단계에서 미리 박아둘 수 있다는 게 신기했어요.

---

## 04. FOREIGN KEY — 부모-자식 관계와 삭제 옵션

직원(jikwon) 테이블과 그 직원의 가족(gajok) 테이블로 부모-자식 관계를 실습했습니다.

```sql
CREATE TABLE jikwon(bun INT PRIMARY KEY, irum VARCHAR(10) NOT NULL, buser CHAR(10));

CREATE TABLE gajok(CODE INT PRIMARY KEY, NAME VARCHAR(10), birth DATETIME, jiwon_bun INT,
FOREIGN KEY(jikwon_bun) REFERENCES jikwon(bun) ON DELETE CASCADE ON UPDATE SET NULL);

-- 직원 삭제 시도
DELETE FROM jikwon WHERE bun = 2; -- 에러: 2번 직원의 가족이 있어서 삭제 불가 (RESTRICT일 때)
DELETE FROM gajok WHERE CODE = 20; -- 먼저 가족을 지우면
DELETE FROM jikwon WHERE bun = 2; -- 그제서야 삭제 성공
```
> 📍 원본 줄 번호: jikwon 생성 122행 / gajok 생성(RESTRICT) 130~131행 / gajok 생성(CASCADE/SET NULL) 134~135행 / 삭제 실습 148~151행

| ON DELETE 옵션 | 부모 삭제 시 자식은? | 실무에서 쓰는 느낌 |
|---|---|---|
| `RESTRICT` (기본) | 자식이 참조 중이면 부모 삭제 자체가 막힘 | "안전벨트" — 실수로 부모를 지워서 자식 데이터가 고아가 되는 걸 방지 |
| `CASCADE` | 부모가 삭제되면 자식도 같이 삭제 | "함께 사라진다" — 게시글 삭제 시 댓글도 같이 삭제되는 경우 |
| `SET NULL` | 부모가 삭제/변경되면 자식의 FK 값이 NULL로 바뀜 | "연결만 끊는다" — 담당자가 퇴사해도 주문 기록 자체는 남겨야 할 때 |

**🐸 느낀 점**: `RESTRICT`, `CASCADE`, `SET NULL`이 그냥 옵션 이름이 아니라 각각 "실수 방지", "함께 삭제", "관계만 끊기"라는 서로 다른 설계 철학이라는 걸 알고 나니, 나중에 실제 서비스를 설계할 때 "이 관계는 CASCADE가 맞나, RESTRICT가 맞나"를 고민하게 될 것 같아요. 방산 데이터처럼 "함부로 지워지면 안 되는" 데이터는 기본적으로 RESTRICT가 안전하겠다는 감이 왔습니다.

---

## 05. DEFAULT / AUTO_INCREMENT — 초기값과 자동 증가

```sql
CREATE TABLE aa(bun INT AUTO_INCREMENT PRIMARY KEY, irum CHAR(10),
juso VARCHAR(50) DEFAULT '역삼동');

INSERT INTO aa(irum) VALUES('국가'); -- juso는 DEFAULT 값으로 자동 채워짐

ALTER TABLE aa AUTO_INCREMENT=100; -- 다음 번호부터 100으로 시작하게 변경
```
> 📍 원본 줄 번호: 163~164행 (테이블 생성), 170행 (DEFAULT 적용 확인), 172행 (AUTO_INCREMENT 값 변경)

**🐸 느낀 점**: `DEFAULT`는 "값을 안 넣었을 때 NULL 대신 채워지는 안전망"이고, `AUTO_INCREMENT`는 "PK를 사람이 직접 관리하지 않아도 되게 해주는 장치"라는 걸 실습하면서 느꼈어요. Python에서 함수 매개변수에 기본값을 주던 것(`def f(x=10)`)이랑 개념적으로 똑같다는 게 재밌었습니다.

---

## 06. Index — 검색 속도를 위한 목차

```sql
CREATE TABLE aa (id INT AUTO_INCREMENT PRIMARY KEY, NAME VARCHAR(20), age INT, city VARCHAR(30));

SELECT *FROM aa WHERE NAME = '강호동'; -- 인덱스가 없으므로 전체 테이블 검색

-- 실행 계획 확인
EXPLAIN SELECT *FROM aa WHERE NAME='강호동'; -- type: ALL - Full Table Scan

-- 검색을 자주 하는 컬럼에 인덱스 생성
CREATE INDEX idx_aa_name ON aa(NAME);
SHOW INDEX FROM aa;

-- 인덱스 삭제
DROP INDEX idx_aa_name ON aa;
```
> 📍 원본 줄 번호: 테이블 생성 242~243행 / EXPLAIN 262행 / INDEX 생성 265행 / INDEX 확인 266행 / INDEX 삭제 282행

Index는 "책의 목차나 색인"에 비유해서 배웠습니다. Index가 없으면 처음부터 끝까지 다 뒤지는 Full Table Scan이 일어나고, Index가 있으면 위치를 바로 찾아간다는 거예요. 대신 `INSERT`/`UPDATE`/`DELETE`가 빈번한 테이블에는 Index 재설정 비용이 든다는 트레이드오프도 함께 배웠습니다.

**🐸 느낀 점**: `EXPLAIN`으로 `type: ALL`이 찍히는 걸 직접 보고 나서야 "아 이래서 검색 속도가 느리다는 거구나"가 체감됐어요. 눈에 안 보이던 성능 문제를 도구로 눈에 보이게 확인한 첫 경험이라 인상 깊었습니다.

---

## 07. ALTER TABLE — 테이블도 나중에 고칠 수 있다

테이블을 한 번 만들었다고 끝이 아니라, 이름/컬럼을 계속 수정할 수 있다는 걸 배웠습니다.

```sql
CREATE TABLE aa(irum CHAR(10), juso VARCHAR(50));

ALTER TABLE aa RENAME kbs;                          -- 테이블 이름 변경
ALTER TABLE aa ADD (job_id INT DEFAULT 10);         -- 컬럼 추가
ALTER TABLE aa CHANGE job_id job_number INT;        -- 컬럼명 변경
ALTER TABLE aa MODIFY job_number VARCHAR(10);       -- 컬럼 타입 변경
ALTER TABLE aa DROP COLUMN job_number;              -- 컬럼 삭제
```
> 📍 원본 줄 번호: CREATE 298행 / RENAME 300행 / ADD 306행 / CHANGE 312행 / MODIFY 315행 / DROP COLUMN 318행

| 명령어 | 하는 일 |
|---|---|
| `RENAME` | 테이블 이름 자체를 변경 |
| `ADD` | 새 컬럼 추가 |
| `CHANGE` | 컬럼 이름(+타입) 변경 |
| `MODIFY` | 컬럼 타입만 변경 (이름은 그대로) |
| `DROP COLUMN` | 컬럼 삭제 |

**🐸 느낀 점**: `CHANGE`와 `MODIFY`가 처음엔 뭐가 다른지 헷갈렸는데, "이름까지 바꾸고 싶으면 CHANGE, 타입만 바꾸고 싶으면 MODIFY"로 구분하니 명확해졌습니다. 이걸 실습하면서 테이블 설계가 한 번에 완벽할 필요는 없고, 나중에 요구사항이 바뀌어도 구조를 고쳐나갈 수 있다는 걸 알게 돼서 마음이 조금 편해졌어요.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| PRIMARY KEY를 컬럼/테이블 레벨 둘 다로 만들 수 있다 | 🟢 |
| CHECK, UNIQUE 조건 위반 에러를 스스로 진단할 수 있다 | 🟢 |
| FOREIGN KEY의 CASCADE/RESTRICT/SET NULL 차이를 설명할 수 있다 | 🟢 |
| EXPLAIN으로 Full Table Scan 여부를 확인할 수 있다 | 🟡 |
| 언제 Index를 걸어야 하는지 스스로 판단할 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

방산 시스템에서 다루는 데이터(장비 이력, 부품 재고, 정비 기록 등)는 "잘못된 값이 절대 들어가면 안 되는" 데이터입니다. 이번 주에 배운 Constraint들 — PK로 중복 방지, FK로 관계 무결성 유지, CHECK로 값 범위 제한 — 은 결국 "AI 모델에 들어가는 데이터가 애초에 깨끗하게 관리되도록" 만드는 기반 작업이라는 생각이 들었습니다. 아무리 좋은 모델을 만들어도 데이터가 더러우면 소용없으니까요.

## NEXT

다음 WEEK 04에서는 이렇게 잘 설계한 Table에서 원하는 데이터를 뽑아오는 방법 — `SELECT`부터 `JOIN`, `SUBQUERY`까지 — 을 정리해보겠습니다. 🐸
