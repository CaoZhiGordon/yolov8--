# YOLOv8 Mosaic Detection

<p align="center">
  <img src="https://img.shields.io/badge/YOLOv8-Ultralytics-blue" alt="YOLOv8">
  <img src="https://img.shields.io/badge/Python-3.8+-green" alt="Python">
  <img src="https://img.shields.io/badge/License-AGPL--3.0-red" alt="License">
</p>

本项目基于 YOLOv8 模型构建，专注于**图像与视频中的马赛克区域检测**。通过训练优化的目标检测模型，可快速识别画面中经过马赛克处理的区域，为内容审核、图像修复等场景提供技术支持。

This project is built on the YOLOv8 model, focusing on detecting mosaic regions in images and videos. It provides a trained object detection model that can quickly identify pixelated/mosaic areas for content moderation, image restoration, and other visual processing tasks.

---

## 功能特性 / Features

- 🎯 **马赛克区域检测** — 精准定位图像/视频中的马赛克区域
- 🖼️ **图片检测** — 支持单张图片的马赛克检测与可视化
- 🎬 **视频检测** — 支持视频流的实时马赛克区域识别
- 🚀 **基于 YOLOv8** — 利用最新的 YOLO 架构，兼顾速度与精度

---

## 项目结构 / Project Structure

```
yolov8-mosaic/
├── README.md
└── ultralytics-main/
    ├── demo_predict.py        # 模型训练脚本
    ├── picture.py             # 图片检测脚本
    ├── 测试.py                # 图片/视频预测测试脚本
    ├── demo测试.ipynb          # Jupyter Notebook 演示
    ├── yolo-bvn.yaml          # 数据集配置文件
    ├── 619673220.mp4          # 示例测试视频
    ├── ultralytics/           # Ultralytics YOLOv8 源码
    ├── pyproject.toml         # 项目依赖配置
    └── ...
```

---

## 快速开始 / Quick Start

### 环境要求 / Requirements

- Python >= 3.8
- PyTorch >= 1.8
- ultralytics

### 安装 / Installation

```bash
# 克隆项目
git clone https://github.com/ashuiGordon/yolov8-mosaic.git
cd yolov8-mosaic/ultralytics-main

# 安装依赖
pip install -e .
```

### 数据集准备 / Dataset Preparation

项目使用自定义数据集，格式遵循 YOLO 标准：

```
datasets/
└── bvn/
    └── images/
        ├── train/    # 训练集图片
        └── val/      # 验证集图片
```

数据集配置文件 `yolo-bvn.yaml`：

```yaml
path: bvn
train: images/train
val: images/val
nc: 1
names:
  0: msk          # 马赛克类别
```

> 你需要自行准备标注数据，标签格式为 YOLO TXT 格式（每行：`class x_center y_center width height`，归一化坐标）。

---

## 使用方法 / Usage

### 1. 训练模型 / Train

```python
from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # 加载预训练权重
model.train(data="yolo-bvn.yaml", epochs=500, batch=16)
```

运行训练脚本：

```bash
python demo_predict.py
```

训练完成后，最佳权重保存在 `runs/detect/train/weights/best.pt`。

### 2. 图片检测 / Image Prediction

```python
from ultralytics import YOLO
import cv2

model = YOLO("./runs/detect/train/weights/best.pt")

# 检测图片并显示结果
results = model.predict(source="your_image.png", show=True, conf=0.5)
```

运行图片检测：

```bash
python picture.py
```

### 3. 视频检测 / Video Prediction

```python
from ultralytics import YOLO

model = YOLO("./runs/detect/train/weights/best.pt")

# 检测视频并实时显示
model.predict(source="your_video.mp4", show=True)
```

### 4. Notebook 演示

打开 `demo测试.ipynb`，可交互式运行图片和视频检测示例。

---

## 训练参数说明 / Training Parameters

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `data` | `yolo-bvn.yaml` | 数据集配置文件路径 |
| `epochs` | 500 | 训练轮数 |
| `batch` | 16 | 批次大小 |
| `model` | `yolov8n.pt` | 基础模型 (n/s/m/l/x) |
| `conf` | 0.5 | 预测置信度阈值 |

可根据 GPU 显存调整 `batch` 大小，或切换更大的基础模型（如 `yolov8s.pt`、`yolov8m.pt`）以提升检测精度。

---

## 应用场景 / Use Cases

| 场景 | 说明 |
|------|------|
| 内容审核 | 自动检测视频/图片中的马赛克区域，辅助审核流程 |
| 图像修复前处理 | 定位马赛克区域后，配合图像修复模型进行去马赛克 |
| 数据标注辅助 | 批量检测马赛克区域，减少人工标注工作量 |
| 视频分析 | 分析视频中马赛克出现的时间段和位置 |

---

## 模型性能 / Performance

基于 YOLOv8n（Nano）架构训练，适合快速推理场景。如需更高精度，建议：

- 增加训练数据量
- 使用更大的模型变体（yolov8s / yolov8m / yolov8l）
- 增加训练轮数
- 调整数据增强策略

---

## 许可证 / License

本项目基于 [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) 许可证开源。

---

## 致谢 / Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) — 目标检测框架
- [YOLO 系列论文](https://docs.ultralytics.com/) — 算法原理参考
