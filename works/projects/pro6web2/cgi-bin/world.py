# cgi-bin/hello.py : 웹용 파이썬
import sys
sys.stdout.reconfigure(encoding='utf-8')  # 한글 깨짐 방지

v1 = '자료1'
v2 = '자료2'

print("Contet-Type:text/html; charset=utf-8")

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>world</title>
</head>
<body>
    <b>World 페이지</b>
    <br/>
    자료출력 :{0},{1}
    <br/>
    <img src="../images/image.jpg"

    <br/>
    <a href="../index.html">메인으로</a>

</body>
</html>
""".format(v1, v2))