# 1회용 서버 
from socket import *
#socket 객체 생성
serversock = socket(AF_INET, SOCK_STREAM) # socket(소켓종류, 소켓유형)
# socket을 이용해 특정 컴과 바인딩(서버의 ip와 port를 연결)
serversock.bind(('192.168.0.35', 8888))

# 연결 대기상태로 전환. 리스너 설정 (연결 정보수 최대 5개까지 허용)
serversock.listen(5) # listen(연결대기수) 5는 최대 연결 대기 수
print('서버 서비스 중...')

#클라이언트의 접속대기
conn,addr = serversock.accept() # 수동적으로 연결을 받음
print('cleient addr : ', addr)

# 클라이러느가 보낸 데이터 수신
msg = conn.recv(1024).decode() # 1kb 단위로 수신된 데이터를 문자열로 변환 
print('from client message :', msg)

#연결종료
conn.close()
serversock.close()