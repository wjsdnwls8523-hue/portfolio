> ⚠️ **이 문서의 `📍 원본 줄 번호` 표시는 정리용 참고 메모입니다.**
> 네이버 블로그에 올릴 때는 지우고 올리세요. 원본 SQL 파일에서 코드 위치를 빠르게 찾기 위한 개인용 태그입니다.

---

# WEEK 05 — Transaction, View, Stored Procedure로 완성하는 SQL

안녕하세요, 개구리연구소장 피터입니다 🐸

3주에 걸친 SQL 학습의 마지막 주입니다. WEEK03에서 Table을 설계하고, WEEK04에서 데이터를 조회하는 법을 배웠다면, 이번 주는 "여러 작업을 안전하게 묶는 법(Transaction)", "복잡한 쿼리를 재사용 가능하게 만드는 법(View)", "로직 자체를 DB 안에 저장해두는 법(Stored Procedure, Function)"을 배웠습니다. SQL이 단순히 "데이터를 조회하는 언어"가 아니라 "절차적으로 프로그래밍도 가능한 언어"라는 걸 이번 주에 처음 느꼈어요.

## 이번 주에 다룬 것들

- Transaction 개념과 `COMMIT` / `ROLLBACK` / `SAVEPOINT`
- `autocommit` 설정을 켜고 끄면서 수동/자동 커밋 차이 체감하기
- Deadlock(교착 상태) 개념 이해하기
- VIEW 생성 / 조회 / 삭제, VIEW의 한계(업데이트/삭제 제한) 확인하기
- VIEW로 또 다른 VIEW 만들기
- Stored Procedure 기본 구조와 `IN` 파라미터 사용하기
- Procedure 안에서 `IF` / `ELSEIF`, `WHILE` 사용하기
- 사용자 정의 Function 만들기 (`RETURNS`, `DECLARE`, `RETURN`)
- 내장 함수 vs 사용자 정의 함수/프로시저 차이 정리하기

---

## 01. Transaction — 여러 작업을 하나의 단위로 묶기

Transaction(트랜잭션)은 여러 SQL 작업을 하나의 작업 단위로 묶어 처리하는 것이라고 배웠습니다. 계좌이체를 예로 들면, "A 계좌 출금"과 "B 계좌 입금"이 둘 다 성공해야 정상 처리고, 중간에 하나라도 실패하면 원래 상태로 되돌려야 한다는 거예요.

```sql
SELECT @@autocommit;      -- 1이면 자동 커밋 상태
SET autocommit = FALSE;   -- 수동으로 전환

DELETE FROM jiktab WHERE jikwonno=3;
SELECT *FROM jiktab;      -- 아직 local 상태에서만 삭제됨
ROLLBACK;                 -- 삭제를 취소하고 원상 복구
SELECT *FROM jiktab;

-- SAVEPOINT로 특정 지점까지만 되돌리기
SAVEPOINT aa;
UPDATE jiktab SET jikwonpay=7777 WHERE jikwonno=5;
ROLLBACK TO SAVEPOINT aa; -- aa 지점까지만 취소, 그 이전 변경은 유지

COMMIT; -- local 변경 사항을 실제 DB에 반영
SET autocommit = TRUE;
```
> 📍 원본 줄 번호: autocommit 확인 1371행 / 수동 전환 1378행 / ROLLBACK 실습 1383~1386행 / COMMIT 실습 1389~1397행 / SAVEPOINT 실습 1400~1413행

| 명령어 | 하는 일 | 되돌릴 수 있는 범위 |
|---|---|---|
| `COMMIT` | 지금까지의 변경을 실제 DB에 확정 반영 | 이후로는 되돌릴 수 없음 |
| `ROLLBACK` | 마지막 COMMIT 이후 변경을 전부 취소 | 트랜잭션 시작 지점까지 |
| `SAVEPOINT` | 트랜잭션 중간에 이름 붙인 저장 지점 생성 | `ROLLBACK TO SAVEPOINT`로 그 지점까지만 취소 |

MariaDB는 `INSERT`/`UPDATE`/`DELETE`를 하면 기본적으로 자동 커밋된다는 것도 처음 알았습니다. 그래서 `SET autocommit = FALSE`로 직접 꺼줘야 이 실습에서처럼 "일단 로컬에서만 바꿔보고, 확인 후 반영할지 취소할지" 결정하는 게 가능했어요.

Deadlock(교착 상태)도 함께 배웠습니다. 두 개 이상의 트랜잭션이 서로 상대방이 가진 자원의 잠금이 풀리기를 기다리며 멈춰버리는 상태로, 해결책은 충돌한 트랜잭션 중 하나를 `COMMIT`이나 `ROLLBACK` 해버리는 것뿐이라고 합니다.
> 📍 원본 줄 번호: 1415~1418행

**🐸 느낀 점**: `autocommit`이 기본적으로 켜져 있다는 걸 모른 채 지금까지 실습해왔다는 사실이 좀 충격이었어요. 평소엔 매번 즉시 반영되고 있었던 거더라고요. `SAVEPOINT`로 부분적으로만 되돌리는 기능은 Python에서 코드 실행 중간 상태를 체크포인트처럼 저장해두는 것과 비슷하다는 생각이 들어서, 완전히 새로운 개념인데도 낯설지 않게 받아들여졌습니다.

---

## 02. VIEW — 저장된 SELECT문, 가상의 테이블

VIEW는 실제 데이터를 따로 저장하는 물리적 테이블이 아니라, `SELECT` 문 자체를 저장해서 테이블처럼 쓸 수 있게 만든 객체라고 배웠습니다. 복잡한 쿼리를 매번 새로 쓰지 않고 재사용할 수 있고, 필요한 컬럼만 보여줘서 보안에도 쓸 수 있다는 장점이 있습니다.

```sql
-- 생성
CREATE OR REPLACE VIEW v_a AS
SELECT jikwonno,jikwonname,jikwonpay FROM jikwon WHERE jikwonibsail < '2010-12-31';

-- 조회 (일반 테이블처럼 사용 가능)
SELECT *FROM v_a;
SELECT SUM(jikwonpay) FROM v_a;

-- 삭제
DROP VIEW v_a;
```
> 📍 원본 줄 번호: 생성 1440~1441행 / 조회 1444~1446행 / v_b 1449~1450행

### 🔨 오늘의 삽질: VIEW는 진짜 테이블이 아니다

VIEW로 데이터를 수정하거나 지우면 원본 테이블에 반영되지 않는 경우가 있다는 걸 직접 겪었습니다.

```sql
CREATE VIEW v_f AS SELECT *FROM jikwon WHERE jikwonpay >= 5000;

UPDATE v_f SET jikwonname = '저팔계' WHERE jikwonno=30; -- VIEW에 조건상 존재하지 않아 원본 갱신 없음
DELETE FROM v_f WHERE jikwonno=30;                      -- 마찬가지로 원본 삭제 없음
```
> 📍 원본 줄 번호: v_f 생성 1474행 / UPDATE 1478행 / DELETE 1483행

또, 원본 테이블 이름을 바꾸면 그 테이블을 참조하던 VIEW가 전부 깨진다는 것도 확인했습니다.

```sql
ALTER TABLE jikwon RENAME kbs;
SELECT *FROM v_a; -- 에러: v_a가 참조하던 jikwon이 더 이상 존재하지 않음
```
> 📍 원본 줄 번호: 1454~1457행

**🐸 느낀 점**: VIEW를 "그냥 저장된 쿼리 결과"로 막연히 생각했는데, 조건에 안 맞는 행을 수정하면 반영이 안 되거나, 원본 테이블 이름이 바뀌면 통째로 깨진다는 걸 직접 에러로 보고 나서야 "VIEW는 원본 테이블에 100% 의존하는 창문 같은 존재구나"라는 감이 왔습니다. `GROUP BY`를 활용한 VIEW(`v_h`, 1492~1494행)나 다른 VIEW를 참조하는 VIEW(`v_e`가 `v_d`를 참조, 1469행)까지 만들어보면서, VIEW도 결국 SELECT문을 조립하는 능력이 그대로 옮겨간다는 걸 느꼈습니다.

---

## 03. Stored Procedure — SQL도 프로그래밍이 된다

Stored Procedure(저장 프로시저)는 자주 쓰는 SQL 작업을 DB 안에 이름 붙여 저장해두고 필요할 때 실행하는 기능입니다. Oracle에서는 PL/SQL이라고 부른다고 하네요. SQL에 조건문, 반복문 같은 절차적 프로그래밍 요소가 들어간다는 게 이번 주 가장 신기했던 부분이었습니다.

```sql
-- 기본 형태
delimiter $$
CREATE OR REPLACE PROCEDURE sp_1()
BEGIN
    SELECT '안녕 프로시저 세상 방문을 환영합니다' AS 제목;
END $$
delimiter ;

CALL sp_1(); -- 프로시저 호출

-- IN 파라미터 + 변수 선언
delimiter $$
CREATE OR REPLACE PROCEDURE sp_2(IN a INT, IN b INT)
BEGIN
    DECLARE x, y INT DEFAULT 0;
    SET x = 10;
    SELECT a+b AS result;
END $$
delimiter ;
CALL sp_2(2,3);

-- IF / ELSEIF 사용
delimiter $$
CREATE OR REPLACE PROCEDURE sp_5(IN p_gogekno INT, IN p_damsano INT)
BEGIN
    IF p_gogekno IS NOT NULL THEN
        SELECT *FROM gogek WHERE gogekno=p_gogekno;
    ELSEIF p_damsano IS NOT NULL THEN
        SELECT *FROM gogek WHERE gogekdamsano = p_damsano;
    ELSE
        SELECT *FROM gogek;
    END IF;
END $$
delimiter ;

-- WHILE 사용
delimiter $$
CREATE OR REPLACE PROCEDURE sp_8(IN p_jik VARCHAR(20))
BEGIN
    DECLARE cnt INT DEFAULT 0;
    DECLARE i INT DEFAULT 0;
    SELECT COUNT(*) INTO cnt FROM jikwon WHERE jikwonjik=p_jik;

    WHILE i < cnt DO
        SELECT jikwonno,jikwonname,jikwonjik,jikwonpay FROM jikwon
        WHERE jikwonjik = p_jik
        ORDER BY jikwonno LIMIT i, 1;
        SET i = i + 1;
    END WHILE;
END $$
delimiter ;
CALL sp_8('대리');
```
> 📍 원본 줄 번호: sp_1(기본형태) 1558~1567행 / sp_2(파라미터+변수) 1571~1580행 / sp_5(IF/ELSEIF) 1617~1633행 / sp_8(WHILE) 1678~1700행

**🐸 느낀 점**: `DECLARE`로 변수를 선언하고 `SET`으로 값을 대입하고, `IF`/`WHILE`로 흐름을 제어하는 걸 보면서 "이거 완전 Python 함수랑 구조가 똑같잖아" 싶었습니다. WEEK02에서 배운 함수, 조건문, 반복문 개념이 SQL이라는 다른 언어 안에서도 똑같이 적용된다는 걸 확인하니, "프로그래밍 언어는 문법만 다르지 사고방식은 통하는구나"라는 걸 체감한 순간이었습니다. 특히 `sp_8`에서 `WHILE`로 한 명씩 순회하며 `LIMIT i, 1`로 행을 하나씩 꺼내는 방식은, Python의 `for i in range(cnt): data[i]`와 정확히 같은 패턴이라 반가웠어요.

---

## 04. 사용자 정의 Function — 값을 반환하는 나만의 함수

```sql
-- BMI 지수 계산 함수
delimiter $$
CREATE OR REPLACE FUNCTION fu_1(height INT, weight INT) RETURNS DOUBLE
BEGIN
    RETURN weight * 10000 / (height * height);
END $$
delimiter ;
SELECT fu_1(175, 65);

-- 전체 직원 연봉 평균을 반환하는 함수
delimiter $$
CREATE OR REPLACE FUNCTION fu_2() RETURNS DOUBLE
BEGIN
    DECLARE res DOUBLE;
    SELECT AVG(jikwonpay) INTO res FROM jikwon;
    RETURN res;
END $$
delimiter ;
SELECT fu_2();
```
> 📍 원본 줄 번호: fu_1 1707~1712행 / fu_2 1717~1725행 (fu_3, fu_4는 1731행, 1746행 부근)

Procedure와 Function이 비슷해 보여서 차이를 표로 정리했습니다.

| 구분 | Stored Procedure | User-Defined Function |
|---|---|---|
| 호출 방식 | `CALL 이름(...)` | `SELECT 이름(...)` 처럼 값처럼 사용 |
| 반환값 | 없어도 됨 (결과셋을 여러 개 출력 가능) | 반드시 하나의 값을 `RETURN` |
| 쓰임새 | 여러 단계의 작업을 절차적으로 처리 | SELECT문 안에서 값 하나를 계산해 끼워 넣을 때 |
| SELECT 절 안에서 사용 | 불가능 | 가능 (`SELECT fu_1(...) FROM ...`) |

**🐸 느낀 점**: Function은 "값 하나를 계산해서 돌려주는 것"에 집중하고, Procedure는 "여러 SQL 작업을 순서대로 처리하는 것"에 집중한다는 차이를 이해하고 나니, Python에서 "값을 리턴하는 함수"와 "여러 부수효과를 실행하는 함수"를 구분해서 설계하던 습관이랑 똑같다는 생각이 들었습니다. `fu_1`처럼 공식 하나를 함수로 감싸두면, 나중에 이 공식이 바뀌어도 호출부는 그대로 두고 함수 내부만 고치면 된다는 것도 실무적으로 와닿았습니다.

---

## 🐸 성장 체크

| 항목 | 상태 |
|---|---|
| COMMIT/ROLLBACK/SAVEPOINT를 상황에 맞게 쓸 수 있다 | 🟢 |
| VIEW가 원본 테이블과 어떻게 연동되는지 설명할 수 있다 | 🟢 |
| Stored Procedure 안에서 IF/WHILE을 쓸 수 있다 | 🟢 |
| Procedure와 Function의 차이를 명확히 구분할 수 있다 | 🟡 |
| Deadlock 상황과 해결책을 설명할 수 있다 | 🟡 |

## 🤔 그런데 이게 방산 AI에서 어디에 쓰일까?

이번 주에 배운 Transaction은 "여러 작업이 다 성공하거나 다 실패해야 하는" 상황을 다루는 법이었는데, 방산 시스템에서 장비 상태를 갱신하거나 재고를 처리할 때도 중간에 실패했다고 데이터가 어중간하게 남으면 안 되니 정확히 같은 원리가 적용될 거라고 생각했습니다. 또 Stored Procedure로 로직을 DB 안에 캡슐화해두는 방식은, AI 파이프라인에서 전처리 로직을 재사용 가능한 함수로 만들어두는 것과 똑같은 설계 철학이라는 걸 느꼈습니다.

이렇게 3주에 걸친 SQL 학습을 마무리했습니다. Table을 안전하게 설계하고(WEEK03), 원하는 데이터를 정확히 뽑아내고(WEEK04), 그 위에서 트랜잭션과 로직까지 다룰 수 있게 됐으니(WEEK05), 다음 단계인 Python + SQL 연동으로 넘어갈 준비가 된 것 같습니다.

## NEXT

다음은 Python과 SQL을 직접 연동해서 실제 애플리케이션처럼 동작하게 만드는 내용을 정리할 예정입니다. 🐸
