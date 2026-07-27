from ultralytics import YOLO

model = YOLO("runs/detect/train/weights/best.pt")

# create an output image with bounding boxes under runs/detect/predict/
# TODO: update this with our picture wearing PPE
results = model("../datasets/construction-ppe/images/case_study", save=True)

# open window to show detections
results[0].show()

persons = 0
violations = 0

for box in results[0].boxes:
    cls = int(box.cls[0])
    label = model.names[cls]

    # count total workers
    if label == "Person":
        persons += 1

    # count safety violations
    if label in ["NO-Hardhat", "NO-Safety Vest"]:
        violations += 1

# calculate compliance score
if persons > 0:
    compliance = ((persons - violations) / persons) * 100
    print(f"Compliance: {compliance:.1f}%")

