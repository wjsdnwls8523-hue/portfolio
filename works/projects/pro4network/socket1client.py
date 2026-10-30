#client
from socket import *

clientsock = socket(AF_INET, SOCK_STREAM) # socket(소켓종류, 소켓유형)
clientsock.connect(('192.168.0.35', 8888)) # 서버에 연결
clientsock.send('안녕하세요. 서버님'.encode()) # 서버에 데이터 전송

clientsock.close() # 연결 종료

#server 실행 중 -client 실행 - server가 메세지 수신 후 종료 