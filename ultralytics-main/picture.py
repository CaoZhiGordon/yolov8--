from ultralytics import YOLO
import cv2
import numpy as np

# 加载训练好的模型
model = YOLO("./runs/detect/train2/weights/best.pt")

# 图片路径
image_path = "/Users/lawgenesis-q6lr/Desktop/ultralytics-main/ply.png"

print("图片持续显示中，按 'q' 键退出...")

# 持续显示图片检测结果
while True:
    # 执行检测
    results = model.predict(source=image_path, show=True, conf=0.5)
    
    # 等待按键，按 'q' 退出
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()