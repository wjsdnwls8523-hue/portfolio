# YOLO Tracking이란?
# 동영상이나 실시간 카메라 영상에서 객체를 탐지하고, 각 객체에
# 고유한 ID를 부여하여 연속된 프레임에서 이동 경로를
# 추적하는 기술로 단순히 객체의 종류와 위치를 탐지하는 것을 넘어,
# 이전 프레임과 현재 프레임의 객체가 동일한 객체인지 판단한다.

import cv2
from ultralytics import YOLO

model = YOLO('yolo11n.pt')

video_path = 'road_car.mp4'
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    print('동영상 확인불가')
    exit()

# 영상 창을 미리 만들고, 맥에서 VS Code 뒤로 숨지 않게 항상 맨 위에 띄우기
window_name = 'YOLO Tracking'
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model.track(
        source=frame,               # 현재 프레임 한 장을 입력
        persist=True,               # 여러 프레임에서 추적 정보를 유지(tracking id)
        tracker='bytetrack.yaml',   # 객체 추적 알고리즘 중 하나
        verbose=False,              # 로그 출력 x
        device='mps'                # 맥 GPU 사용
    )
    result = results[0]

    if result.boxes is not None and result.boxes.id is not None:
        boxes = result.boxes.xyxy.cpu().numpy()
        ids = result.boxes.id.cpu().numpy().astype(int)

        # 탐지된 객체들의 클래스 번호 얻기
        class_ids = result.boxes.cls.cpu().numpy().astype(int)

        # 박스좌표, 추적 ID, 클래스 번호를 하나로 묶어 반복 처리
        for box, track_id, class_id in zip(boxes, ids, class_ids):
            x1, y1, x2, y2 = map(int, box)
            class_name = result.names[class_id]
            print(f'ID:{track_id} class:{class_name} box:({x1}, {y1}, {x2}, {y2})')

    # yolo가 탐지한 결과(박스 + ID + 클래스명)를 그린 이미지
    annotated_frame = result.plot()

    # 화면에 맞게 크기 줄여서 출력
    display_frame = cv2.resize(annotated_frame, (960, 540))
    cv2.imshow(window_name, display_frame)

    # q 누르면 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 영상이 끝나도 창이 바로 닫히지 않게 마지막 장면에서 대기 (q 누르면 종료)
while True:
    if cv2.waitKey(100) & 0xFF == ord('q'):
        break

cap.release()  # 자원 해제
cv2.destroyAllWindows()