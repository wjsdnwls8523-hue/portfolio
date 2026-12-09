import torch

# MPS backend가 이 PyTorch 빌드에 포함돼 있는지
print("MPS built:", torch.backends.mps.is_built())
# 지금 이 Mac에서 실제로 쓸 수 있는지 (True가 나와야 GPU 사용 가능)
print("MPS available:", torch.backends.mps.is_available())

import torch
import time

# MPS를 쓸 수 있으면 GPU, 안 되면 CPU를 고름
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
print("사용 장치:", device)

# 큰 행렬 두 개를 만들고 .to(device)로 GPU로 보냄
a = torch.randn(4000, 4000).to(device)
b = torch.randn(4000, 4000).to(device)

start = time.time()
c = a @ b                  # 행렬 곱셈이 GPU에서 실행됨
torch.mps.synchronize()    # GPU 작업은 비동기라서 끝날 때까지 기다려야 시간이 정확하게 나옴
print("걸린 시간:", round(time.time() - start, 4), "초")



# YOLO는 이미지를 한 번만 보고 객체의 위치(바운딩 박스)와 종류(클래스)를 동시에 예측하는 실시간 객체 탐지(Object Detection) 알고리즘
# 작동 방식: 이미지를 격자(Grid)로 나눈 뒤 각 영역에서 객체의 경계 상자와 신뢰도를 한 번에 계산하고, 겹치는 상자는 비최대 억제(NMS)로 정리
# 특징 및 활용: 단일 신경망으로 처리해 속도가 빠르며, Ultralytics YOLO 계열처럼 객체 탐지뿐 아니라 분할, 자세 추정 등에도 활용
# 자율주행, 보안 감시, 드론, 스마트시티, 물류·제조 검사 등에 쓰임

import os 
os.environ['KMP_DUPLICATE_LIB_OK']='True' 

# pip install ultralytics opencv-python

import ultralytics
ultralytics.checks()

from ultralytics import YOLO

model = YOLO("yolo11n.pt")  # Load a pretrained YOLO11n
print(model.names, len(model.names))  # class names and number of classes
# CoCo dataset has 80 classes, so len(model.names) should be 80
# 총 약 33만장의 이미지로 구성되며, 약 20만장의 어노테이션이 제공 
# 80개 객체를 다루고, object detection, segmentation, pose estimation 등 다양한 작업에 활용 가능
# 평가지표는 평균 정밀도(mAP)로, mAP@0.5는 IoU 0.5 기준, mAP@0.5:0.95는 IoU 0.5~0.95 평균을 의미
print()


# 이미지 읽기 
from PIL import Image
import matplotlib.pyplot as plt
import sys
import koreanize_matplotlib

image_path = "./yolo_imgs/dog.jpg"

try:
    image = Image.open(image_path)
    plt.imshow(image)
    plt.axis('off')
    plt.title('Image 보기')
    plt.show()

except Exception as e:
    print("이미지 파일을 열 수 없습니다:", e)
    sys.exit()

# YOLO 모델로 객체 탐지 수행
import cv2 
import numpy as np
from torchvision.ops import box_iou
import torch

try:
    #results = model(image)
    results = model(image, conf=0.25) #신뢰도 25% 이상이면 객체 감지 
    print('results:', results[0].orig_shape)
except Exception as e:
    print("OpenCV를 사용하여 이미지를 열 수 없습니다:", e)
    sys.exit()

# Pillow 이미지를 numpy 배열로 변환
image = np.array(image)
print('image shape:', image.shape)              #image shape: (183, 275, 3)
print('image[:5, :5]의 픽셀값 :', image[:5, :5] ) 
print('image[0, 0]의 픽셀값 :', image[0, 0] )     #image[0, 0]의 픽셀값 : [70 61 30]

# 이미지 영역 자르기 
cropped = image[:100, :100]  # 이미지의 왼쪽 상단 100x100 영역 자르기
#print('cropped :', cropped)
plt.imshow(cropped)
plt.axis('off')
plt.show()

print()
# 모델 성능 지표 알아보기 
# IoU 계산 코드 : torchvision.ops.box_iou() 함수를 사용하면 간단하게 계산가능 
# 실제 정답 Bounding Box : 좌표 형식 : x1, y1, x2, y2 (왼쪽 위 꼭짓점 좌표와 오른쪽 아래 꼭짓점 좌표)
from torchvision.ops import box_iou

true_boxes = torch.tensor([[50, 40, 400, 350]], dtype=torch.float32)  # 실제 정답 Bounding Box
pred_boxes = results[0].boxes.xyxy.cpu()  # YOLO 모델이 예측한 Bounding Box 좌표
iou = box_iou(true_boxes, pred_boxes)  # IoU 계산
print('IoU(교집합영역 / 합집합영역):', iou)  # IoU 출력

# YOLO 모델의 mAP(Mean Average Precision) 계산 
metrics = model.val(data='coco8.yaml')
print('Precision:', metrics.box.mp) # Precision            0.5641923132032615
print('Recall:', metrics.box.mr)    # Recall 출력           0.85
print('mAP@50:', metrics.box.map50)  # mAP@50 출력          0.8613526268593246
print('mAP@75:', metrics.box.map75)    # mAP@75 출력        0.6981769605531981
print('mAP@50:95:', metrics.box.map)  # mAP@50:95 출력      0.6371045973592719
print('-----------------')

#감지된 이미지에 박스 채우기 
image=cv2.cvtColor(image, cv2.COLOR_RGB2BGR)  # OpenCV는 BGR 형식 사용

dog_detected = False

for result in results:
    try:
        for box in result.boxes:
            #print(box)
            x1, y1, x2, y2 = map(int, box.xyxy[0])  # 좌표를 정수로 변환
            print(x1, y1, x2, y2)

            label = result.names[int(box.cls[0])]  # 클래스 이름 가져오기
            print(label)
            print('box.conf:', box.conf[0])  # 신뢰도 출력
            confidence = box.conf[0].item()  # 신뢰도를 float로 변환
            print('confidence:', confidence)

            if label == 'dog' and confidence > 0.4:
                dog_detected = True

            # 박스 그리기
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)  # 초록색 박스

            # 클래스, 신뢰도 텍스트 출력 
            cv2.putText(image, f'{label} {confidence:.2f}', (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    except Exception as e:
        print("결과 처리 중 오류 발생:", e)

plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))  # BGR을 RGB로 변환하여 표시
plt.axis('off')
plt.show()

# 감지 결과 이미지 파일로 저장 
cv2.imwrite('output.jpg', image)