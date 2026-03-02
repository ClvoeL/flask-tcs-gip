"""
前后端联调测试脚本
用于测试Flask后端API接口是否正常工作
"""
import requests
import json
import time

# 后端API基础URL
BASE_URL = "http://127.0.0.1:5000"

def test_recipe_api():
    """测试配方管理API"""
    print("=== 测试配方管理API ===")
    
    # 1. 获取所有配方
    print("1. 获取所有配方...")
    try:
        response = requests.get(f"{BASE_URL}/api/recipe/")
        print(f"   响应状态: {response.status_code}")
        if response.status_code == 200:
            recipes = response.json()
            print(f"   获取到 {len(recipes)} 个配方")
            for recipe in recipes:
                print(f"   - {recipe['name']}: 目标温度{recipe['target_temp']}°C, 持续时间{recipe['duration']}s")
        else:
            print(f"   获取配方失败: {response.text}")
    except Exception as e:
        print(f"   获取配方异常: {e}")
    
    # 2. 添加新配方
    print("\n2. 添加新配方...")
    try:
        new_recipe = {
            "name": "联调测试配方",
            "target_temp": 75.0,
            "duration": 120,
            "heating_rate": 1.5
        }
        response = requests.post(f"{BASE_URL}/api/recipe/", 
                                json=new_recipe,
                                headers={'Content-Type': 'application/json'})
        print(f"   响应状态: {response.status_code}")
        if response.status_code == 201:
            added_recipe = response.json()
            print(f"   添加成功: {added_recipe['name']}")
        else:
            print(f"   添加失败: {response.text}")
    except Exception as e:
        print(f"   添加配方异常: {e}")

def test_control_api():
    """测试温控模拟API"""
    print("\n=== 测试温控模拟API ===")
    
    # 1. 获取当前状态
    print("1. 获取当前状态...")
    try:
        response = requests.get(f"{BASE_URL}/api/control/status")
        print(f"   响应状态: {response.status_code}")
        if response.status_code == 200:
            status = response.json()
            print(f"   运行状态: {'运行中' if status['is_running'] else '已停止'}")
            print(f"   当前温度: {status['current_temp']}°C")
            print(f"   目标温度: {status['target_temp']}°C")
        else:
            print(f"   获取状态失败: {response.text}")
    except Exception as e:
        print(f"   获取状态异常: {e}")
    
    # 2. 启动模拟（如果未运行）
    print("\n2. 启动温控模拟...")
    try:
        payload = {
            "custom_params": {
                "target_temp": 80.0
            }
        }
        response = requests.post(f"{BASE_URL}/api/control/start", 
                                json=payload,
                                headers={'Content-Type': 'application/json'})
        print(f"   响应状态: {response.status_code}")
        if response.status_code == 200:
            print(f"   {response.json()['msg']}")
        else:
            print(f"   启动失败: {response.text}")
    except Exception as e:
        print(f"   启动模拟异常: {e}")
    
    # 等待几秒观察温度变化
    print("\n3. 等待5秒观察温度变化...")
    time.sleep(5)
    
    # 3. 再次获取状态
    print("4. 再次获取状态...")
    try:
        response = requests.get(f"{BASE_URL}/api/control/status")
        if response.status_code == 200:
            status = response.json()
            print(f"   当前温度: {status['current_temp']:.2f}°C")
            print(f"   目标温度: {status['target_temp']}°C")
            print(f"   运行状态: {'运行中' if status['is_running'] else '已停止'}")
        else:
            print(f"   获取状态失败: {response.text}")
    except Exception as e:
        print(f"   获取状态异常: {e}")
    
    # 4. 停止模拟
    print("\n5. 停止温控模拟...")
    try:
        response = requests.post(f"{BASE_URL}/api/control/stop")
        print(f"   响应状态: {response.status_code}")
        if response.status_code == 200:
            print(f"   {response.json()['msg']}")
        else:
            print(f"   停止失败: {response.text}")
    except Exception as e:
        print(f"   停止模拟异常: {e}")

def main():
    """主测试函数"""
    print("开始前后端联调测试...")
    print(f"目标API地址: {BASE_URL}")
    
    # 测试配方API
    test_recipe_api()
    
    # 测试控制API
    test_control_api()
    
    print("\n=== 联调测试完成 ===")

if __name__ == "__main__":
    main()