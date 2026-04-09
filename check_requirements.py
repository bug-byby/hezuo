# -*- coding: utf-8 -*-
"""
检查项目运行所需的依赖和文件
"""
import os
import sys

def check_files():
    """检查必需文件"""
    print("=" * 50)
    print("检查项目文件...")
    print("=" * 50)

    basedir = os.path.dirname(__file__)
    wuzi_dir = os.path.join(basedir, 'wuzi_detect')

    # 必需文件列表
    required_files = [
        ('main.py', '主程序文件'),
        ('log/MyTextLog.py', '日志模块'),
        ('yolo/detect.py', 'YOLO检测模块'),
        ('yolo/utils/plots.py', '绘图工具'),
        ('templates/index.html', 'Web界面模板'),
        ('static/style.css', '样式文件'),
    ]

    missing_files = []
    for file_path, desc in required_files:
        full_path = os.path.join(wuzi_dir, file_path)
        if os.path.exists(full_path):
            print(f"[OK] {desc}: {file_path}")
        else:
            print(f"[X] 缺少 {desc}: {file_path}")
            missing_files.append(file_path)

    # 检查模型文件
    print("\n" + "=" * 50)
    print("检查模型文件...")
    print("=" * 50)

    weight_dir = os.path.join(wuzi_dir, 'yolo/weight')
    if not os.path.exists(weight_dir):
        os.makedirs(weight_dir)
        print(f"[!] 创建模型目录: yolo/weight")

    model_files = []
    if os.path.exists(weight_dir):
        for file in os.listdir(weight_dir):
            if file.endswith('.pt'):
                size = os.path.getsize(os.path.join(weight_dir, file)) / (1024*1024)
                model_files.append((file, size))

    if model_files:
        for file, size in model_files:
            print(f"[OK] 模型文件: {file} ({size:.2f} MB)")
    else:
        print("[X] 缺少模型文件!")
        print("   需要: yolo/weight/last.pt (约165 MB)")
        missing_files.append('yolo/weight/last.pt')

    return missing_files

def check_dependencies():
    """检查Python依赖"""
    print("\n" + "=" * 50)
    print("检查Python依赖...")
    print("=" * 50)

    required_packages = {
        'cv2': 'opencv-python',
        'numpy': 'numpy',
        'torch': 'torch',
        'flask': 'flask',
        'flask_cors': 'flask-cors',
        'PIL': 'Pillow',
        'yaml': 'PyYAML',
        'requests': 'requests',
    }

    missing_packages = []
    for module, package in required_packages.items():
        try:
            __import__(module)
            print(f"[OK] {package}")
        except ImportError:
            print(f"[X] 缺少 {package}")
            missing_packages.append(package)

    return missing_packages

def main():
    missing_files = check_files()
    missing_packages = check_dependencies()

    print("\n" + "=" * 50)
    print("检查总结")
    print("=" * 50)

    if not missing_files and not missing_packages:
        print("所有依赖都已就绪,可以运行项目!")
        print("\n运行命令:")
        print("  cd wuzi_detect")
        print("  python main.py")
        return 0
    else:
        if missing_files:
            print("\n缺少以下文件:")
            for file in missing_files:
                print(f"   - {file}")

        if missing_packages:
            print("\n缺少以下Python包:")
            for pkg in missing_packages:
                print(f"   - {pkg}")
            print("\n安装命令:")
            print("  pip install " + " ".join(missing_packages))

        return 1

if __name__ == '__main__':
    sys.exit(main())
