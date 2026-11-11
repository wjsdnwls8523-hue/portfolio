# Naive Bayes 분류
# iris data 활용 

import numpy as np
import pandas as pd

# Regression에 사용되는 Lib(범용)
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import StandardScaler, MinMaxScaler # 표준화와 정규화
# 표준화와 정규화
# : 표준화 : 데이터들의 평균을 '0', 표준편차를 '1'로 만드는 방식
# : 정규화 : '0~1'사이의 수치값으로 바꾸는 방식

# Classification에 사용되는 Lib(범용)
from sklearn.linear_model import LogisticRegression
# LogisticRegression : 이항분류 뿐 아니라 다항분류(다중클래스)를 지원하고 있다.

iris = datasets.load_iris()
print(iris.keys())
# 결과 : 
# dict_keys(['data', 'target', 'frame', 'target_names', 'DESCR', 'feature_names', 'filename', 'data_module'])

print("iris.target : ", iris.target)

print(iris.data[:3])

print(np.corrcoef(iris.data[:2], iris.data[:3])[0, 1])

x = iris.data[:, [2, 3]]  # 꽃잎 length, width
y = iris.target
print(x.shape, y.shape)
print(x[:3], y[:3], set(map(int, y)))

print('\n train / test split (7:3)')
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size = 0.3, random_state=0)
print(x_train.shape, x_test.shape, y_train.shape, y_test.shape)
print(x_train[:3], x_test[:3], y_train[:3], y_test[:3])
print()

'''
# 표준화 :
print("표준화")
sc = StandardScaler()
sc.fit(x_train)
sc.fit(x_test)
x_train = sc.transform(x_train)
x_test = sc.transform(x_test)
print(x_train[:3])
print(x_test[:3])

origin_x_train = sc.inverse_transform(x_train)
print("원복한 초기 데이터 : ", origin_x_train[:3])
print()
'''

# 분류 모델 생성
from sklearn.neighbors import KNeighborsClassifier
model = KNeighborsClassifier(n_neighbors=5)
print(model)

model.fit(x_train, y_train)

# 분류(Classification)결과를 예측
y_pred = model.predict(x_test)
print('예측값 : ', y_pred)
print("실제값 : ", y_test)

# 모델 성능 확인
print(f"총 갯수 : {len(y_test)}, 오류수 : {(y_test != y_pred).sum()}")
print(f"분류 정확도 : {accuracy_score(y_test, y_pred)}")
conf_mat = confusion_matrix(y_test, y_pred)
print("혼동행렬 : \n", conf_mat)

print("분류정확도 : \n", np.trace(conf_mat) / np.sum(conf_mat))

print(f"train score : {model.score(x_train, y_train)}")
print(f"test score : {model.score(x_test, y_test)}")

# 모델이 학습이 끝난 후 검증이 끝난 모델을 저장한 후 읽기
import joblib

# 1. 모델 저장
joblib.dump(model, 'ex20model.sav')

# 2. 모델 읽어오기
read_model = joblib.load('ex20model.sav')
print(read_model)
# 결과 : GaussianNB()   # 수정 : 주석도 실제 저장되는 모델(GaussianNB)에 맞게 변경

print("새 값으로 예측하기 ---------------")
new_data = np.array([[5.5, 2.2]])

'''
sc = StandardScaler()
sc.fit(new_data)
new_data = sc.transform(new_data) 
'''
new_pred = read_model.predict(new_data)
print("클래스별 분류 확률 : ", read_model.predict_proba(new_data))  # 수정 : GaussianNB는 decision_function이 없으므로 predict_proba로 확률 확인
print("예측 클래스 : ", new_pred)


# 시각화  ->  iris데이터로 예제를 들 때 이 시각화는 자주 사용한다!!
import matplotlib.pyplot as plt

import koreanize_matplotlib
from matplotlib.colors import ListedColormap

def plot_decision_regionFunc(X, y, classifier, test_idx=None, resolution=0.02, title=''):
    markers = ('s', 'x', 'o', '^', 'v')
    colors = ('r', 'b', 'lightgreen', 'gray', 'cyan')
    cmap = ListedColormap(colors[:len(np.unique(y))])

    x1_min, x1_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    x2_min, x2_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    xx, yy = np.meshgrid(np.arange(x1_min, x1_max, resolution), np.arange(x2_min, x2_max, resolution))

    Z = classifier.predict(np.array([xx.ravel(), yy.ravel()]).T)
    Z = Z.reshape(xx.shape)

    plt.contourf(xx, yy, Z, alpha=0.5, cmap=cmap)   
    plt.xlim(xx.min(), xx.max())
    plt.ylim(yy.min(), yy.max())

    X_test = X[test_idx, :]
    for idx, cl in enumerate(np.unique(y)):
        plt.scatter(x=X[y==cl, 0], y=X[y==cl, 1], color=cmap(idx), marker=markers[idx], label=cl)

    if test_idx:
        X_test = X[test_idx, :]
        plt.scatter(X_test[:, 0], X_test[:, 1], c=[], linewidth=1, marker='o', s=80, label='testset')

    plt.xlabel('꽃잎 길이')
    plt.ylabel('꽃잎 너비')
    plt.legend(loc=2)
    plt.title(title)
    plt.show()

x_combined_std = np.vstack((x_train, x_test))
y_combined = np.hstack((y_train, y_test))
plot_decision_regionFunc(X=x_combined_std, y=y_combined, classifier=read_model, test_idx=range(105, 150), title='scikit-learn제공')