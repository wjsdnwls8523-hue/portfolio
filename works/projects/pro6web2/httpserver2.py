# CGIHTTPRequestHandler : SimleHTTPRequestHandler의 확장 클래서 
# HTML . CSS 같은 정적 파일도 서비스 하면서,
#/cgi-bin 아래의 Python 프로그램 같은 CGI 스크립트도 실행할 수 있게 해주는 클래스
# get, post 모두 지원 가능 
# CGI(Common Gateway Interface)
#     : 웹 서버와 외부 프로그램 사이에서 정보를 주고받는 방법이나 규약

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