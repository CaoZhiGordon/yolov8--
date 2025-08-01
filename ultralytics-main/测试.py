from ultralytics import YOLO

# 加载模型
model = YOLO("./runs/detect/train3/weights/best.pt")

# 视频路径
# source = "/Users/lawgenesis-q6lr/Desktop/ultralytics-main/619673220.mp4"
source = "/Users/lawgenesis-q6lr/Desktop/ultralytics-main/datasets/bvn/images/train/BlurMoment_Mosaic_2025_6_30_21_20 (1).png"
# source = "screen"
# 预测并显示结果
model.predict(source=source, show=True)

# print(model.predict(source=source, show=True))