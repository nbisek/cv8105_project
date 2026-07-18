from ultralytics import YOLO

model = YOLO("yolov8n.pt")

# create detect.py
model.train(
    data="datasets/construction-ppe/data.yaml",
    epochs=20,
    imgsz=640
)