# 복수 이미지 탐지 결과를 Dataframe에 저장 후 통계, csv 저장 

import os 
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import ultralytics
from ultralytics import YOLO
import matplotlib.pyplot as plt
import koreanize_matplotlib
import cv2
import numpy as np 
from datetime import datetime
import pandas as pd

model = YOLO('yolo11n.pt')
img_dir = './yolo_imgs'
img_paths = [os.path.join(img_dir, f) for f in os.listdir(img_dir) \
                    if f.lower().endswith(('.jpg','.jpeg','.png'))]

print(img_paths)

records = []

for path in img_paths:
    results = model(path, conf=0.25, verbose = False)[0]
    boxes = results.boxes
    names = results.names

    if len(boxes) ==0:
        records.append({
            'image':os.path.basename(path),
            'object_count':0,          # 아래 칼럼 이름과 똑같이 object_count 로 통일
            'classes':'',
            'avg_confidence':0.0
        })
        continue
    cls_ids = boxes.cls.cpu().numpy().astype(int)
    #print(cls_ids)
    confs = boxes.conf.cpu().numpy()
    #print(confs)
    classes = [names[i] for i in cls_ids]
    #print(classes)
    avg_conf = float(confs.mean())

    records.append({
        'image':os.path.basename(path),
        'object_count':len(cls_ids),
        'classes':', '.join(sorted(set(classes))),   # 예) 'cat, dog'
        'avg_confidence':round(avg_conf, 3)

    })
df = pd.DataFrame(records)
pd.set_option('display.max_columns', None)
print(df)

# csv로 저장 
df.to_csv('yolo6_report.csv', index=False, encoding='utf-8-sig')
print('csv 파일로 저장 :yolo6_report.csv')
print(df.head(3))

num_images = len(df)
total_objects = df['object_count'].sum()
print('total_objects :', total_objects)

# 전체 신뢰도 평균 (객체가 탐지된 이미지만 대상)
average_avg_conf = df.loc[df['avg_confidence'] >0, 'avg_confidence'].mean() if total_objects >0 else 0.0
print('average_avg_conf :', average_avg_conf)

#클래스 별 등장 빈도 
class_counts = {}
for cls_str in df['classes']:
    if cls_str:
        for c in cls_str.split(", "):   # 저장할 때 ', ' 로 이어 붙였으므로 ', ' 로 나눔
            class_counts[c] = class_counts.get(c, 0) +1

# 출력 
print('처리 결과 요약 정리')
print(f'총 이미지 수 : {num_images}')
print(f'총 탐지 객체 수 : {total_objects}')
print(f'전체 신뢰도 평균 : {average_avg_conf:.3f}')
print(f'클래스 별 등장 이미지 수 : ')
for k, v in class_counts.items():
    print(f' {k} : {v}')

print(df[['object_count', 'avg_confidence']].describe())

max_obj = df.loc[df['object_count'].idxmax()]   # object_count 가 가장 큰 행
print('객체가 가장 많이 감지된 이미지는 \n', max_obj)

#평균 신뢰도 막대 그래프 
plt.figure(figsize=(8,4))
plt.bar(df['image'], df['avg_confidence'])   # x : 이미지 이름, 막대 높이 : 평균 신뢰도
plt.title('이미지 신뢰도 평균')
plt.xlabel('이미지')
plt.ylabel('평균 신뢰도')
plt.ylim(0,1)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()