from ultralytics import YOLO

# 加载模型并检测图片
model = YOLO("yolov8n.pt")

model.train(data="yolo-bvn.yaml",epochs=500,batch=16)
