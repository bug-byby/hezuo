# -*- coding: utf-8 -*-
"""
污渍检测API测试脚本
"""
import requests
import json
import os

def test_wuzi_detection(image_path):
    """
    测试污渍检测API

    Args:
        image_path: 图片路径
    """
    # API地址
    url = "http://localhost:8888/Detect_wuzi"

    # 检查文件是否存在
    if not os.path.exists(image_path):
        print(f"错误：图片文件不存在: {image_path}")
        return

    print(f"正在检测图片: {image_path}")
    print("-" * 50)

    # 发送请求
    try:
        response = requests.post(url, data={"wuzi": image_path}, timeout=30)

        # 解析结果
        result = response.json()

        # 打印结果
        print("API响应:")
        print(json.dumps(result, ensure_ascii=False, indent=2))

        # 分析结果
        print("\n" + "=" * 50)
        if result.get("status") == "001":
            print("✓ 检测到污渍")
            data = result.get("data", {})
            wuzi_list = data.get("wuzi", [])
            print(f"  污渍数量: {len(wuzi_list)}")
            for i, wuzi in enumerate(wuzi_list, 1):
                position = wuzi.get("position")
                similarity = wuzi.get("similarity")
                print(f"  污渍 {i}:")
                print(f"    位置: {position}")
                print(f"    相似度: {similarity}")
            print(f"\n标注图片路径: {data.get('markImagePath')}")

        elif result.get("status") == "002":
            print("✓ 未检测到污渍")
            print("  图片干净")

        elif result.get("status") == "003":
            print("✗ 错误: base64为空")

        elif result.get("status") == "004":
            print("✗ 系统出错")
            print(f"  消息: {result.get('message')}")

        else:
            print(f"未知状态: {result.get('status')}")

    except requests.exceptions.ConnectionError:
        print("✗ 错误: 无法连接到服务器")
        print("  请确保服务器正在运行在 http://localhost:8888")

    except requests.exceptions.Timeout:
        print("✗ 错误: 请求超时")
        print("  检测时间过长，请稍后重试")

    except Exception as e:
        print(f"✗ 错误: {str(e)}")


if __name__ == "__main__":
    # 测试图片路径（请替换为实际的图片路径）
    test_image = r"D:\24考研课\项目\wuzi_detect\wuzi_detect\img\IMG_20220703_211407.jpg"

    # 如果测试图片不存在，提示用户
    if not os.path.exists(test_image):
        print("请提供有效的测试图片路径")
        print("用法: python test_api.py <图片路径>")
        print(f"示例: python test_api.py {test_image}")

        # 尝试从命令行获取路径
        import sys
        if len(sys.argv) > 1:
            test_image = sys.argv[1]
        else:
            # 列出img目录中的图片
            img_dir = r"D:\24考研课\项目\wuzi_detect\wuzi_detect\img"
            if os.path.exists(img_dir):
                print(f"\n可用的测试图片:")
                for file in os.listdir(img_dir):
                    if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                        print(f"  {os.path.join(img_dir, file)}")
            sys.exit(1)

    # 执行测试
    test_wuzi_detection(test_image)
