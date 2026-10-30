# 커피는 한잔에 200원. 100원 넣고 커피를 요구하면 요금 부족 메세지 출력 
#400원 넣고 2잔 요구하면 두 잔 출력 
#500원 넣고 1잔 요구하면 300원 반납

# 출력 형태 -----------
# 동전을 입력하세요 : 400
# 몇 잔을 원하세요 : 2
# 커피 2잔과 잔돈 0원 

class CoinIn:
    def __init__(self):
        self.coin =0
        self.change =0

    def culc(self, cup_count):
        price = cup_count * 200 

        if self.coin < price: 
            print("요금이 부족합니다.")
        else:
            self.change = self.coin - price  
            print(f"커피 {cup_count}잔과 잔돈 {self.change}원")

class Machine:
    def __init__(self):
        self.cupCount =1 
        self.coin_in = CoinIn() 

    def showData(self):
        while True:
            self.coin_in.coin = int(input("동전을 입력하세요"))
            self.cupCount = int(input("몇 잔을 원하세요"))

            self.coin_in.culc(self.cupCount)

            #계속 실행 여부 판단
            answer = input("계속할까요?(y/n) :")
            if answer.lower() == 'n':
                print("종료합니다")
                break

if __name__ == "__main__": #'응용프로그램의 시작이구나'라는 것을 알려줌, 굳이 쓰지않아도 실행된다.     
    #machine = Machine()
    #machine.showData()
    Machine().showData()
    