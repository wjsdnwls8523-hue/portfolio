#1 ~ 100 사이의 정수 중 3의 배수이나 2의 배수가 아닌 수를 출력하고, 합을 출력
"""
su =[]
sum=0

for i in range(1,101):
    if i %3 ==0 and i %2 !=0:
        su.append(i)
        sum += i

print('3의 배수이나 2의 배수가 아닌 수', su)
print('합', sum)
"""
i=0
total = 0
while i <= 100:
    if i %3==0 and i%2!=0:
        print(i, end=' ')
        total += i
    i += 1
print(f'합은 {total}')
"""
print('---------------')

#2 ~ 5 까지의 구구단 출력

for n in [2,3,4,5]:
    print('{}단'.format(n))
    for i in [1,2,3,4,5,6,7,8,9]:
        print('{0}*{1} = {2}'.format(n,i, n*i))

print('----------------')
#3 ~ 100 사이의 정수 중 “짝수는 더하고, 홀수는 빼서” 최종 결과 출력

t =0
for i in range(1,101):
    if i %2 ==0:
        t += 1
    else:
        t -= 1
print("최종결과", t)

print('-------------')
# 문4) -1, 3, -5, 7, -9, 11 ~ 99 까지의 모두에 대한 합을 출력

total =0
start =-1
for num in range(1,100,2):
    total += num * start
    start *= -1


print("최종합계", total)

print('-----------')

#문5) 1 ~ 100 사이의 숫자 중 각 자리 수의 합이 10 이상인 수만 출력


# 문6) 1부터 시작해서 누적합이 처음으로 1000을 넘는 순간의 숫자와 그때의 합을 출력


num=0
total=0
while total <1000:
    num +=1
    total += num
print(f'1000이상:{num}')
print(f'합계: {total}')

# 문7) 구구단을 출력하되 결과가 30을 넘으면 해당 단 중단하고 다음 단으로 이동



# 문8) 1 ~ 1000 사이의 소수(1보다 크며 1과 자신의 수 이외에는 나눌 수 없는 수)와 그 갯수를 출력




# continue 연습 문제
# 문제1) 1부터 50까지의 숫자 중 3의 배수는 건너뛰고 나머지 수만 출력하라
i=1
while i <=50:
    if i%3==0:
        if i%4==0 or i%6==0 or i%5!=0:
            i+=1
            continue
        print(i)
        total += i
        i +=1
    print('total:', total)





# 문제2) 1부터 100까지 출력하되 4의 배수, 6의 배수는 건너뛴다. 그 외의 수 중 5의 배수만 출력하고 그들의 합도 출력하라             
# 
"""                                                                                              