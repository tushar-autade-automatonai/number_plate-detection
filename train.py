from ultralytics import YOLO

def main():
    model = YOLO("yolo11n.pt")  # pretrained model

    model.train(
        data="num_plate/data.yaml",
        epochs=50,
        imgsz=640,
        batch=8
    )

if __name__ == "__main__":
    main()
