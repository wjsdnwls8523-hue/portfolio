# 유기견 탐지 후 음성 안내 

# pip install gTTS   <= colab
# pip install playsound==1.2.2

from gtts import gTTS  # <= colab 용 
# from IPython.display import Audio <= colab 

import subprocess   # 맥 기본 재생 명령(afplay)을 파이썬에서 실행하기 위해 사용

'''
def testTts(message):
    tts = gTTS(text=message, lang='ko')
    tts.save('test.mp3')
    subprocess.run(['afplay', 'test.mp3'])

message = '겨울에 비가 가을 장마처럼 꾸준히 내리는 오늘 드디어 그 끝을 보는건가 만세'
testTts(message)
'''

import os 
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import ultralytics
from ultralytics import YOLO
import matplotlib.pyplot as plt
import koreanize_matplotlib
import cv2
import numpy as np 
from datetime import datetime

# 보호소 정보 안내 함수 (음성)
def show_shelter_info_func(region,shelters,detected_info):
    shelter_info = shelters.get(region, shelters['기본'])
    pet_summary = f"{detected_info['count']}마리 ({','.join(detected_info['labels'])})"

    message = (
        f'유기동물 탐지 결과 : \n'
        f' - 탐지된 동물 수 : {detected_info["count"]}\n'
        f' - 종류 : {",".join(detected_info["labels"])}\n\n'
        f' {region} 지역 보호소 정보 : \n\n{shelter_info}'
    )

    print('\n 보호소 정보 : ',message)

    # 음성 안내 
    try: 
        tts = gTTS(text=f'{region} 지역에 유기된 {pet_summary}가 감지 되었습니다.\
                가까운 보호소는 {shelter_info}입니다', lang='ko')
        tts.save('shelter.mp3')
        # display(Audio('shelter.mp3', autoplay=True))   # colab용
        subprocess.run(['afplay', 'shelter.mp3'])         # 맥용 : 기본 재생 명령 afplay로 mp3 재생
    except Exception as e: 
        print(f'(음성안내 실패 : {type(e).__name__}-{e})')


def handle_stray_pet_func(region, shelters, detected_info):
    print('유기동물로 추정됩니다.')
    show_shelter_info_func(region,shelters,detected_info)

"""
region = '강남'
shelters = {
    '서울':'서울 반려동물 보호센터:02-1234-5678',
    '기본':'전국 유기동물 보호연합:1577-7878'
}

detected_info ={
    'count':3,
    'labels':['호랑이','사자','코끼리']
}

handle_stray_pet_func(region, shelters, detected_info)
"""

#탐지 정보 로그 저장 
def save_detection_log_func(image_path, detection_data):
    log_file = "yolo5_log.txt"
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(file=log_file, mode='a', encoding='utf-8') as f:
        f.write(f'\n[{now}] 이미지:{image_path}\n')
        f.write(f'탐지된 객체 수 : {len(detection_data)}\n')
        for d in detection_data:
            f.write(f'{d["label"]} : box={d["box"]}, confidence={d["confidence"]:.2f}\n')
        f.write('-' * 30 + '\n')
    print(f'탐지 결과가 {log_file}에 저장됨')

# 유기 동물 감지 함수 
def detect_pets_func(image_path):
    pet_desc = {
        'dog':'개',
        'cat':'고양이'
    }
    shelters = {
        "서울":"서울 반려동물 보호센터:02-1234-5454",
        "부산":"부산 반려동물 보호센터:051-4544-5675",
        "기본":"전국 보호연합: 1577-9999"
    }
    stray_keywords = ['street','road','outside','stray']

    model = YOLO('yolo11n.pt')
    image = cv2.imread(image_path)

    if image is None:
        print('이미지를 볼 수 없음')
        return
    results = model(image)
    detected_pets = []   # 탐지된 동물 이름 (예: 'dog', 'cat')
    detected_data = []   # 탐지된 동물 상세 정보 (이름, 박스 위치, 확률)

    for result in results:
        for box in result.boxes:
            x1,y1,x2,y2 = map(int, box.xyxy[0])
            label = result.names[int(box.cls[0])]
            confidence = box.conf[0].item()
            #print(label)

            if label in pet_desc:
                detected_pets.append(label)
                detected_data.append({
                    'label':pet_desc[label],
                    'box':(x1,y1,x2,y2),
                    'confidence':confidence
                })
                cv2.rectangle(image, (x1,y1),(x2,y2),(0,255,0),2)
                cv2.putText(image, f'{label}:{confidence:.2f}', (x1, y1 -3),\
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5,(0,255,0),2)

    # 결과 이미지 저장
    out_path = 'yolo5_outok.jpg'
    cv2.imwrite(out_path, image)
    print(f'감지된 결과를 파일로 저장 : {out_path}')

    #이미지 시각화 
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.axis('off')
    plt.show()

    if detected_pets:
        print('반려동물탐지결과 :')
        for pet in set(detected_pets):   # set : 중복 제거 (dog가 2마리여도 한 번만 출력)
            print(f'- {pet_desc.get(pet,pet)}')

        # 탐지 정보 로그 저장 
        save_detection_log_func(image_path, detected_data)

        #유기 동물 조건 확인 : 이미지 파일명으로 확인 
        if any(pet in ['dog','cat'] for pet in detected_pets) and \
                any(keyword in image_path.lower() for keyword in stray_keywords):
            detected_info = {
                "count":len(detected_data),
                "labels":set([d['label'] for d in detected_data])
            }
            handle_stray_pet_func(
                region='서울', shelters=shelters, detected_info=detected_info
            )
        else:
            print('반려동물이 감지되었으나 유기동물 조건에 해당하지 않아요')
    else:
        print('감지된 유기동물이 없어요 ')


detect_pets_func('yolo_imgs/street_cat.jpg')