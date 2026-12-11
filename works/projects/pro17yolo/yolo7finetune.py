# pip install pyyaml

#Zip 파일을 직접 다운로드한 경우 
from pathlib import Path
import zipfile

BASE_DIR = Path(__file__).resolve().parent

ZIP_PATH = BASE_DIR / "AquariumDataset.zip"
DATASET_DIR = BASE_DIR / "AquariumDataset"   # 실제로 압축이 풀려 있는 폴더 이름
RUNS_DIR = BASE_DIR / "runs"                  # YOLO 학습/예측 결과를 저장할 폴더 (pro17yolo/runs)

if DATASET_DIR.exists():
    # 맥은 다운로드할 때 zip을 자동으로 풀어 주는 경우가 많음 → 이미 폴더가 있으면 그대로 사용
    print('이미 압축 해제된 폴더 사용 :', DATASET_DIR)
elif ZIP_PATH.exists():
    # zip 파일만 있으면 압축 해제
    with zipfile.ZipFile(ZIP_PATH, "r") as target_file:
        target_file.extractall(DATASET_DIR)
    print('압축해제 완료 :', DATASET_DIR)
else:
    raise FileNotFoundError(f'데이터셋이 없습니다. {ZIP_PATH} 또는 {DATASET_DIR} 를 준비하세요.')

# --------------

# 사용자 정의 YAML 생성하기 
import yaml
from pprint import pprint

original_yaml = DATASET_DIR / 'data.yaml'

with open(original_yaml, 'r', encoding='utf-8')as f:
    original_data = yaml.safe_load(f)
print('원본 YAML 내용 ---')
pprint(original_data)

# class 정보 추출 
# 원본 data.yaml 의 names 에는 클래스 이름 대신 README 문장이 잘못 들어가 있음
# → Aquarium 데이터셋의 실제 클래스 7개로 직접 지정
class_names = ['fish', 'jellyfish', 'penguin', 'puffin', 'shark', 'starfish', 'stingray']
num_classes = len(class_names)
print('클래스 이름 :', class_names)
print('클래스 개수 :', num_classes)

# 데이터 이미지와 라벨 갯수 확인 
for split in ['train','valid','test']:
    image_dir = DATASET_DIR / split / 'images'
    label_dir = DATASET_DIR / split / 'labels'
    # p.suffix 는 '.jpg' 처럼 점(.)이 포함되어 있으므로 비교 대상에도 점을 붙임
    images = [p for p in image_dir.glob('*') if p.suffix.lower() in ('.jpg','.jpeg','.png')]
    labels = list(label_dir.glob('*.txt'))
    print(f'{split:5s} : 이미지 {len(images)}개, 라벨 {len(labels)}개')

# 사용자 정의 YAML 사용 
data = {
    'path': DATASET_DIR.as_posix(),
    'train':'train/images',
    'val': 'valid/images',
    'test':'test/images',
    'nc': num_classes,
    'names':class_names
}

custom_yaml = DATASET_DIR / 'Aquarium_Data.yaml'
with open(custom_yaml, 'w', encoding='utf-8')as f:
    yaml.safe_dump(data, f, sort_keys=False, allow_unicode=True)
with open(custom_yaml, 'r', encoding='utf-8')as f:
    print(f.read())

from ultralytics import YOLO
import numpy as np 
from glob import glob 

model = YOLO('yolo11n.pt')
print('파인튜닝 전 ---')
print(type(model.names), len(model.names))
print(model.names)

# patience : 검증 성능이 10 epoch 동안 좋아지지 않으면 조기 종료
# device='mps' : 맥 GPU(Apple Silicon)로 학습
# project, name : 학습 결과를 pro17yolo/runs/detect/train 에 저장 (지정하지 않으면 엉뚱한 폴더에 저장됨)
model.train(data=str(custom_yaml), epochs=1, patience=10, batch=32, imgsz=416, workers=0, device='mps',
            project=str(RUNS_DIR / 'detect'), name='train')

print('파인튜닝 후 ---')
print(type(model.names), len(model.names))
print(model.names)

# 테스트 이미지 데이터 생성 및 확인 
test_image_list = glob(str(DATASET_DIR / 'test' / 'images' / '*'))
print(len(test_image_list))

test_image_list.sort()
for i in range(len(test_image_list)):
    print('i=', i, test_image_list[i])

# 이미지 내의 객체 검출 - predict 수행 
# project, name : 예측 결과를 pro17yolo/runs/detect/predict 에 저장
results = model.predict(
    source=str(DATASET_DIR / 'test' / 'images'),
    save = True,
    imgsz =416,
    project=str(RUNS_DIR / 'detect'),
    name='predict')
print(type(results), len(results))

# 클래스 별 검출 결과 집계 및 출력하기 
for result in results:
    uniq, cnt =np.unique(result.boxes.cls.cpu().numpy(), return_counts=True)
    uniq_cnt_dict = dict(zip(uniq, cnt))
    print('\n{class num : counts}=', uniq_cnt_dict, '\n')

    for c in result.boxes.cls:
        print('class num=', int(c), ', class_name=', model.names[int(c)])

predict_dir = Path(results[0].save_dir)
detected_image_list = glob(str(predict_dir / '*'))
detected_image_nums = len(detected_image_list)
print('detected_image_nums :', detected_image_nums)
print('detected_image_list :',detected_image_list)

print('\n파인튜닝된 모델로 새로운 이미지(fish.jpeg)에 대하여 객체 검출')
import matplotlib.pyplot as plt 
import koreanize_matplotlib

# 파인튜닝된 모델 
best_model_path = model.trainer.best 
print('최적 모델 경로 :', best_model_path)

model = YOLO(str(best_model_path))
image_path = BASE_DIR / 'fish.jpeg'

# project, name : fish.jpeg 예측 결과를 pro17yolo/runs/detect/predict_fish 에 저장
results = model.predict(source=str(image_path), save=True, imgsz=416,
                        project=str(RUNS_DIR / 'detect'), name='predict_fish')
print('결과 저장 폴더 :', results[0].save_dir)

# 이미지 확인 : 저장된 파일을 다시 읽지 않고, 박스가 그려진 결과 이미지를 바로 가져옴
result_img = results[0].plot()          # BGR 형식의 numpy 배열 (박스와 라벨이 그려져 있음)
result_img = result_img[:, :, ::-1]     # BGR → RGB (matplotlib은 RGB 순서로 그림)
plt.imshow(result_img)
plt.axis('off')
plt.title('욜로로 물고기 객체 탐지 결과')
plt.show()

# 테스트 데이터셋의 실제 성능 평가 
metrics = model.val(
    data = str(custom_yaml), split='test', imgsz=416, workers=0

)
print('precision :', metrics.box.mp)
print('Recall :', metrics.box.mr)
print('mAP@50 :', metrics.box.map50)
print('mAP@75 :', metrics.box.map75)
print('mAP@50:95 :', metrics.box.map)

