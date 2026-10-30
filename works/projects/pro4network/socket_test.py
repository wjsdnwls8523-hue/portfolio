# 네트워크 : 두 대 이상의 컴퓨터나 장치를 서로 연결하며 데이터를 주고 
# 받을 수 있도록 구성한 통신 환경
# 네트워킹 : 네트워크를 만들고, 연결하고, 통신하게 하는 모든 활동
#          : PC와 서버연결, TCP/IP 통신, 소켓통신, 인터넷 연결 ...

# socket : 소켓(socket)은 프로세스가 네트워크 세계로 데이터를 내보내거나 
# 혹은 그 세계로부터 데이터를 받기 위한 실제적인 창구 역할을 한다. 
# 그러므로 프로세스가 데이터를 보내거나 받기 위해서는 반드시 소켓을 열어서 
# 소켓에 데이터를 써보내거나 소켓으로부터 데이터를 읽어들여야한다. 
# 프로그램과 프로그램이 네트워크를 통해 데이터를 주고받기 위해 사용하는 
# 연결 지점 + socket 이란 TCP/IP의 프로그래머 인터페이스이다. 
# 통신 기기간 대화가 가능하도록 하는 통신 방식으로 클라이언트/서버 모델에 기초한다. 

# TCP : 연결을 맺고 신뢰성 있게 데이터를 전달하는 열결지향 프로토콜 
#     : 클라이언트 프로그램(socket) -> 네트워크 -> 서버 프로그램 

# UDP : 연결 없이 빠르게 데이터를 전달하는 비연결지향 프로토콜 

import socket

print(socket.getservbyname('http', 'tcp'))  # 80
print(socket.getservbyname('https', 'tcp')) #443
print(socket.getservbyname('ftp', 'tcp')) #21 파일전송
print(socket.getservbyname('ssh', 'tcp')) #22 원격접속
print(socket.getservbyname('smtp', 'tcp')) #25 메일전송
print(socket.getservbyname('pop3', 'tcp')) #110 메일수신
print()

# 특정 웹서버의 id address 확인 
print(socket.getaddrinfo('www.daum.net', 443, proto=socket.SOL_TCP))

print(socket.getaddrinfo('www.naver.com', 443, proto=socket.SOL_TCP))