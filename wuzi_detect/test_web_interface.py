# -*- coding: utf-8 -*-
"""
测试Web界面是否正常工作
"""
import requests
import sys

def test_web_interface():
    """测试Web界面"""
    print("=" * 60)
    print("测试Web界面访问")
    print("=" * 60)

    # 测试URL
    urls = [
        "http://localhost:8888/",
        "http://localhost:8888/dashboard",
        "http://127.0.0.1:8888/",
    ]

    for url in urls:
        print(f"\n测试访问: {url}")
        try:
            response = requests.get(url, timeout=5)
            print(f"✓ 状态码: {response.status_code}")
            print(f"✓ 内容长度: {len(response.text)} 字符")

            if response.status_code == 200:
                print(f"✓ 界面可访问")
                # 检查是否包含HTML
                if '<!DOCTYPE html>' in response.text or '<html' in response.text:
                    print(f"✓ 返回HTML页面")
                else:
                    print(f"⚠ 返回非HTML内容")
            else:
                print(f"✗ 访问失败")

        except requests.exceptions.ConnectionError:
            print(f"✗ 无法连接到服务器")
            print(f"  请确保服务器正在运行: python main.py")
        except Exception as e:
            print(f"✗ 错误: {e}")

def test_api():
    """测试API接口"""
    print("\n" + "=" * 60)
    print("测试API接口")
    print("=" * 60)

    # 测试图片路径
    test_image = r"D:\24考研课\项目\wuzi_detect\wuzi_detect\img\IMG_20220703_211407.jpg"

    print(f"\n测试图片: {test_image}")

    # 检查文件是否存在
    import os
    if not os.path.exists(test_image):
        print(f"✗ 测试图片不存在")
        return

    print(f"✓ 图片文件存在")

    # 测试API
    url = "http://localhost:8888/Detect_wuzi"
    print(f"\n调用API: {url}")

    try:
        response = requests.post(
            url,
            data={"wuzi": test_image},
            timeout=30
        )

        print(f"✓ 状态码: {response.status_code}")

        if response.status_code == 200:
            print(f"✓ API调用成功")

            # 解析JSON
            try:
                result = response.json()
                print(f"\n返回结果:")
                print(f"  status: {result.get('status')}")
                print(f"  message: {result.get('message')}")

                if result.get('status') == '001':
                    data = result.get('data', {})
                    wuzi_count = len(data.get('wuzi', []))
                    print(f"  污渍数量: {wuzi_count}")
                elif result.get('status') == '002':
                    print(f"  未检测到污渍")
                else:
                    print(f"  错误状态")

            except Exception as e:
                print(f"✗ JSON解析失败: {e}")
                print(f"  响应内容: {response.text[:200]}")
        else:
            print(f"✗ API调用失败")

    except requests.exceptions.ConnectionError:
        print(f"✗ 无法连接到服务器")
        print(f"  请确保服务器正在运行")
    except requests.exceptions.Timeout:
        print(f"✗ 请求超时")
    except Exception as e:
        print(f"✗ 错误: {e}")

if __name__ == "__main__":
    print("\n[TEST] Stain Detection System - Web Interface Test")
    print("=" * 60)

    # 测试Web界面
    test_web_interface()

    # 测试API
    test_api()

    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)
