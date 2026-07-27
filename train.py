from ultralytics import YOLO

model = YOLO("yolov8n.pt")

# create detect.py
model.train(
    data="construction-ppe.yaml",
    epochs=20,
    imgsz=640
)