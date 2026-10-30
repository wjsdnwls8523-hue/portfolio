from flask import Flask, render_template, request, redirect, url_for, jsonify
from db import get_connFunc

app = Flask(__name__)

@app.get("/")
def index():
    return render_template("index.html")

# 전체 직원조회
@app.get("/acorn/jikwon")
def jikwon_list():  # mariadb command로 확인
    # sql 변수는 함수 안에서 정의됨
    sql = """
        select jikwonno, jikwonname, busername, jikwonjik, jikwonpay,
        year(jikwonibsail) as ibsayear
        from jikwon
        inner join buser on jikwon.busernum = buser.buserno
        order by jikwonno
    """

    # 아래 with문들도 반드시 함수 안쪽(4칸 들여쓰기)에 있어야 sql을 쓸 수 있음
    with get_connFunc() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()

    return jsonify({"ok": True, "data": rows})

# 직원 1명 조회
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

# 전체 부서조회
@app.get("/acorn/buser")
def buser_list():  # mariadb command로 확인
    # sql 변수는 함수 안에서 정의됨
    sql = """
        select * from buser order by buserno
    """

    # 아래 with문들도 반드시 함수 안쪽(4칸 들여쓰기)에 있어야 sql을 쓸 수 있음
    with get_connFunc() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()

    return jsonify({"ok": True, "data": rows})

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

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)