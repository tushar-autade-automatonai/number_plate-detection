from ultralytics import YOLO
import cv2

model = YOLO("runs/detect/train4/weights/best.pt")

img_path = "test.jpg"  # change this to your image

results = model(img_path)

for r in results:
    im_array = r.plot()
    cv2.imshow("Detection", im_array)
    cv2.waitKey(0)

cv2.destroyAllWindows()