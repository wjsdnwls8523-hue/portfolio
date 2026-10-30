#client
from socket import *

clientsock = socket(AF_INET, SOCK_STREAM) # socket(소켓종류, 소켓유형)
clientsock.connect(('192.168.0.35', 7788)) # 서버에 연결
clientsock.send('안녕 반가워요'.encode()) # 서버에 데이터 전송
print('수신자료:', clientsock.recv(1024).decode()) # 서버에서 수신한 데이터 출력

clientsock.close() # 연결 종료

#server 실행 중 -client 실행 - server가 메세지 수신 후 종료 