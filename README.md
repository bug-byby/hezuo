# Wuzi Detect (污渍检测系统)

基于YOLOv5的污渍检测系统，提供REST API接口进行图像污渍识别。

## 项目简介

这是一个生产就绪的计算机视觉检测系统，专门用于识别和定位图像中的污渍。系统基于YOLOv5深度学习模型，提供高性能的GPU加速推理服务。

## 技术栈

- **深度学习框架**: PyTorch >= 1.7.0
- **计算机视觉**: OpenCV >= 4.1.2
- **Web框架**: Flask >= 1.1.2
- **目标检测**: YOLOv5
- **数值计算**: NumPy >= 1.18.5

## 功能特性

- ✅ RESTful API接口
- ✅ GPU加速推理（支持多GPU）
- ✅ 实时污渍检测
- ✅ 自动绘制边界框
- ✅ 完整的日志系统
- ✅ 结果持久化存储
- ✅ 参数可配置

## 安装

### 环境要求

- Python >= 3.7
- CUDA (推荐，用于GPU加速)

### 安装依赖

```bash
# Windows (推荐使用Anaconda)
pip install -r wuzi_detect/requirements.txt

# Linux/Mac
pip install -r wuzi_detect/requirements.txt

# 使用国内镜像源（加速安装）
pip install -r wuzi_detect/requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 使用方法

### 启动服务

```bash
# 使用默认参数启动（GPU 0）
cd wuzi_detect
python main.py

# 自定义参数
python main.py --conf=0.25 --imgsz=640

# 在另一GPU上启动（GPU 1）
python main1.py
```

### 配置参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--weights` | 模型权重文件路径 | `yolo/weight/last.pt` |
| `--imgsz` | 推理图像尺寸 | `640` |
| `--conf` | 置信度阈值 | `0.25` |
| `--iou` | NMS IoU阈值 | `0.45` |
| `--max` | 每张图最大检测数 | `1000` |
| `--augment` | 是否使用数据增强 | `True` |

## API接口

### 请求格式

```
POST http://localhost:8888/Detect_wuzi
Content-Type: multipart/form-data

参数: wuzi (base64编码的图片路径字符串)
```

### 响应格式

#### 检测到污渍 (status: 001)
```json
{
  "status": "001",
  "message": "成功",
  "data": {
    "imagePath": "原始图片路径",
    "markImagePath": "标注后的图片保存路径",
    "wuzi": [
      {
        "position": [x1, y1, x2, y2],
        "similarity": 0.9577
      }
    ]
  }
}
```

#### 未检测到污渍 (status: 002)
```json
{
  "status": "002",
  "message": "no wuzi",
  "data": null
}
```

### Python调用示例

```python
import requests
import base64

# 准备图像路径
image_path = "/path/to/image.jpg"

# 发送请求
url = "http://localhost:8888/Detect_wuzi"
response = requests.post(url, data={"wuzi": image_path})

# 解析结果
result = response.json()
print(result)
```

## 性能指标

- **CPU (i7)**: 单次识别 < 5秒
- **GPU (P40)**: 单次识别 < 0.5秒

## 目录结构

```
wuzi_detect/
├── main.py                 # 主程序 (GPU 0)
├── main1.py                # 副程序 (GPU 1)
├── requirements.txt        # 依赖包列表
├── data.json              # API响应格式示例
├── log/                   # 日志模块
│   ├── MyTextLog.py       # 自定义日志类
│   └── LoggerCall.py      # 日志包装器
├── yolo/                  # YOLOv5框架
│   ├── detect.py          # 检测类
│   ├── models/            # 模型定义
│   ├── utils/             # 工具函数
│   └── weight/            # 模型权重
├── result_json/           # JSON结果存储
├── result_wuzi/           # 检测到污渍的图像
└── result_no_wuzi/        # 无污渍图像
```

## 应用场景

- 工业质检：检测产品表面污渍
- 医疗影像：识别病灶或异常
- 清洁机器人：视觉导航
- 纺织行业：布料缺陷检测
- 汽车制造：车身清洁度检测

## 注意事项

1. 模型权重文件 `yolo/weight/last.pt` 需要单独下载
2. 首次运行会自动创建结果存储目录
3. 日志文件会按日期自动分割
4. 建议使用GPU以获得最佳性能

## 许可证

本项目基于 YOLOv5 (GPL-3.0 license) 开发

## 联系方式

如有问题，请提交 Issue 或 Pull Request。
