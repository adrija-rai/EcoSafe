from ultralytics import YOLO

print("=" * 50)
print("EcoSafe - Training Pothole Detection Model")
print("=" * 50)

# Load pretrained model
model = YOLO("yolo11n.pt")

# Train on the dataset
results = model.train(
    data="datasets/data.yaml",
    epochs=30,
    imgsz=640,
    batch=4,
    workers=2,
    project="models",
    name="pothole_training"
)

print("\nTraining completed successfully!")