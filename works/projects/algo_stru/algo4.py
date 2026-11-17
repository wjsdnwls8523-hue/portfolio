# 병합 정렬(Merge sort)
# 대표적인 분할 정복(Divide and Conquer) 기반의 정렬 알고리즘 
# 핵심 동작 방식 
# 1. 분할 (Divide) : 정렬할 전체 리스트를 원소가 1개 또는 0개가 될때까지 절반(2개)으로 나눈다
# 2. 정복 (Conquer) : 쪼개진 부분 리스트를 각각 재귀적으로 정렬.
# 3. 결합 (Combine) : 정렬된 두 개의 부분 리스트를 하나의 정렬된 리스트로 병합.

# 방법1 : 이해위주 
# 전체 흐름 
# 1) 리스트를 반으로 나눔. 1개씩 남을 때까지 계속 나누기
# 2) 각각 다시 merge_sort() 함수로 정렬 
# 3) 정렬된 두 리스트를 하나로 합친다(merge)
# 이때 합치면서 정렬된 상태를 유지한다. 

def merge_sort(a):
    n = len(a)

    if n <=1:
        return a
    mid = n//2 # 중간을 기준으로 두 그룹으로 분할 

    # 참고 : 함수는 독립적인 공간을 갖는다. 아래의 g1, g2는 서로 불간섭 
    g1 = merge_sort(a[:mid]) # 재귀
    print(f'g1 :{id(g1)},{g1}')
    g2 = merge_sort(a[mid:]) # 재귀 
    print(f'g2 :{id(g2)},{g2}')

    # 두 그룹을 하나로 병합 
    result = []
    while g1 and g2:
        print(g1[0], ' ',g2[0])
        if g1[0] < g2[0]:
            result.append(g1.pop(0))
        else:
            result.append(g2.pop(0))

    #g1과 g2중 소진된 것은 skip 
    while g1:
        result.append(g1.pop(0))

    while g2:
        result.append(g2.pop(0))
    return result

d=[6,8,3,1,2,4,7,5]
print(merge_sort(d))

print('-----------')
# 방법 2 : 일반 알고리즘 
# 재귀호출이 정렬된 리스트를 반환 
# 병합도 새 리스트를 만들어 반환 
# 원본 리스트는 그대로이고 정렬된 결과는 새 리스트에 저장 

def merge_sort2(a):
    if len(a) <=1:
        return a 

    mid = len(a) //2
    left = merge_sort2(a[:mid])
    print(f'left:{id(left)}, {left}')
    right = merge_sort2(a[mid:])
    print(f'right:{id(right)}, {right}')


    result = []
    i = j= 0

    #병합 
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # 남은 요소 추가 
    result += left[i:]
    result += right[j:]
    return result
d=[6,8,3,1,2,4,7,5]
sorted_d = merge_sort2(d)
print(sorted_d)

print('-----------')
import numpy as np 

x = [1,2,3,4,5]
y= [8,7,6,4,5]

print('상관계수 : ', np.corrcoef(x,y))

print('----------------')
from scipy import stats
import numpy as np


teacher1 = [71, 58, 92, 78, 71, 68, 67, 88, 88, 60, 80, 70, 68, 82, 78]
teacher2 = [50, 65, 75, 91, 67, 39, 81, 68, 97, 86, 66, 60, 65, 55, 58]

print('강사1 평균 : ', np.mean(teacher1))
print('강사2 평균 : ', np.mean(teacher2))

t_result = stats.ttest_ind(teacher1, teacher2)
print('t-value : ', t_result[0])
print('p-value : ', t_result[1])

if t_result[1] > 0.05:
    print('강사에 따른 성적 차이가 없다')
else:
    print('강사에 따른 성적 차이가 있다')

print('-------------')
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data = pd.read_csv('titanic_data.csv', usecols=['Survived', 'Pclass', 'Sex', 'Age','Fare'])
print(data.head(2), data.shape)  

data["Sex"] = data["Sex"].astype(object) 

data.loc[data["Sex"] == "male","Sex"] = 0
data.loc[data["Sex"] == "female", "Sex"] = 1
print(data["Sex"].head(2))
print(data.columns)

feature = data[["Pclass", "Sex", "Fare"]]
label = data["Survived"]


x_train, x_test, y_train, y_test = train_test_split(feature, label, test_size=0.3, random_state=12)


model = DecisionTreeClassifier()
model.fit(x_train, y_train)


y_pred = model.predict(x_test)
print('예측값 : ', y_pred[:5])
print('실제값 : ', y_test[:5].values)
print('분류 정확도 : ', accuracy_score(y_test, y_pred))

print('-----------------')
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

data = pd.read_csv('bike_dataset.csv')
print(data.head(2))
print(data.columns)

data['datetime'] = pd.to_datetime(data['datetime'])
data['year'] = data['datetime'].dt.year
data['month'] = data['datetime'].dt.month
data['hour'] = data['datetime'].dt.hour

feature = data[['season','holiday','workingday','weather','temp','atemp','humidity','windspeed','year','month','hour']]
label = data['count']

x_train, x_test, y_train, y_test = train_test_split(feature, label, test_size=0.3, random_state=12)

model = RandomForestRegressor(random_state=12)
model.fit(x_train, y_train)

print('특성 중요도 : ', model.feature_importances_)

feature2 = data[['hour', 'temp', 'humidity', 'workingday', 'season']]
x_train, x_test, y_train, y_test = train_test_split(feature2, label, test_size=0.3, random_state=12)

model2 = RandomForestRegressor(random_state=12)
model2.fit(x_train, y_train)

y_pred = model2.predict(x_test)
print('예측값 : ', y_pred[:5])
print('실제값 : ', y_test[:5].values)

r2 = r2_score(y_test, y_pred)
print('결정계수: ', r2)

if r2 > 0.5:
    print('대여횟수를 잘 예측')
else:
    print('예측을 잘 못함')