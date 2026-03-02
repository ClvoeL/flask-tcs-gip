"""
测试仿真服务功能
测试温度控制仿真的核心功能
"""
import sys
import os
import time
import threading

# 添加项目路径到sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.models.thermal_model import ThermalChamberSimulator


class MockDatabase:
    """模拟数据库连接，用于测试"""
    def __init__(self):
        self.temp_data = []
        self.log_data = []
    
    def insert_temp_data(self, sim_id, sim_data):
        """模拟插入温度数据"""
        self.temp_data.append({
            "sim_id": sim_id,
            "data": sim_data,
            "timestamp": time.time()
        })
        print(f"[DB] 插入温度数据: SimID={sim_id}, 温度={sim_data['current_temp']}°C")
    
    def log_sim_data(self, sim_id, sim_data):
        """模拟记录仿真日志"""
        self.log_data.append({
            "sim_id": sim_id,
            "data": sim_data,
            "timestamp": time.time()
        })
        print(f"[DB] 记录仿真日志: SimID={sim_id}, 功率={sim_data['current_power']}W")


# 创建模拟数据库实例
mock_tdengine = MockDatabase()
mock_sqlite = MockDatabase()


# 全局字典：管理所有运行中的仿真任务
running_simulations = {}


def start_simulation(sim_id, recipe_params):
    """启动仿真任务：传仿真ID+配方参数"""
    print(f"\n=== 启动仿真任务 {sim_id} ===")
    
    # 1. 初始化温控模型
    simulator = ThermalChamberSimulator()
    simulator.set_params(recipe_params)
    simulator.set_mode("AUTO")  # 默认自动模式
    
    print(f"目标温度: {recipe_params.get('target_temp', 40)}°C")
    print(f"PID参数: Kp={recipe_params.get('Kp', 20)}, Ki={recipe_params.get('Ki', 0.5)}, Kd={recipe_params.get('Kd', 0)}")
    
    # 2. 启动独立线程运行仿真
    def sim_thread():
        step_count = 0
        while sim_id in running_simulations:
            step_count += 1
            # 计算下一秒温度
            sim_data = simulator.step()
            
            # 3. 把数据存到数据库（模拟）
            mock_tdengine.insert_temp_data(sim_id, sim_data)
            mock_sqlite.log_sim_data(sim_id, sim_data)
            
            # 4. 显示实时数据
            print(f"[仿真 {sim_id}] 第{step_count}秒: 温度={sim_data['current_temp']}°C, "
                  f"目标={sim_data['target_temp']}°C, 功率={sim_data['current_power']}W, "
                  f"模式={sim_data['control_mode']}")
            
            time.sleep(1)  # 每秒1次
    
    thread = threading.Thread(target=sim_thread)
    running_simulations[sim_id] = {"simulator": simulator, "thread": thread}
    thread.start()
    return {"code": 0, "msg": "仿真启动成功", "sim_id": sim_id}


def stop_simulation(sim_id):
    """停止仿真任务"""
    print(f"\n=== 停止仿真任务 {sim_id} ===")
    if sim_id in running_simulations:
        running_simulations.pop(sim_id)
        print(f"仿真任务 {sim_id} 已停止")
        return {"code": 0, "msg": "仿真停止成功"}
    print(f"仿真任务 {sim_id} 不存在")
    return {"code": 1, "msg": "仿真任务不存在"}


def switch_sim_mode(sim_id, mode, manual_power=0.0):
    """切换仿真模式（自动/手动）"""
    print(f"\n=== 切换仿真模式 {sim_id} ===")
    if sim_id in running_simulations:
        simulator = running_simulations[sim_id]["simulator"]
        simulator.set_mode(mode, manual_power)
        print(f"仿真任务 {sim_id} 已切换为 {mode} 模式")
        if mode == "MANUAL":
            print(f"手动功率设置为: {manual_power}W")
        return {"code": 0, "msg": f"切换为{mode}模式成功"}
    print(f"仿真任务 {sim_id} 不存在")
    return {"code": 1, "msg": "仿真任务不存在"}


def test_basic_simulation():
    """测试基本的温度控制仿真"""
    print("\n" + "="*60)
    print("测试1: 基本温度控制仿真")
    print("="*60)
    
    # 配方参数
    recipe_params = {
        "target_temp": 50.0,  # 目标温度50度
        "Kp": 20.0,           # PID参数
        "Ki": 0.5,
        "Kd": 0.0,
        "T_env": 25.0,        # 环境温度
        "k_env": 0.02,        # 散热系数
        "k_heater": 0.5,      # 加热效率
        "C": 10.0             # 热容
    }
    
    # 启动仿真
    result = start_simulation("sim_001", recipe_params)
    print(f"启动结果: {result}")
    
    # 运行10秒
    time.sleep(10)
    
    # 停止仿真
    result = stop_simulation("sim_001")
    print(f"停止结果: {result}")
    
    # 等待线程结束
    time.sleep(1)


def test_mode_switching():
    """测试模式切换功能"""
    print("\n" + "="*60)
    print("测试2: 模式切换功能")
    print("="*60)
    
    # 配方参数
    recipe_params = {
        "target_temp": 40.0,
        "Kp": 15.0,
        "Ki": 0.3,
        "Kd": 0.0,
        "T_env": 25.0,
        "k_env": 0.02,
        "k_heater": 0.5,
        "C": 10.0
    }
    
    # 启动仿真
    result = start_simulation("sim_002", recipe_params)
    print(f"启动结果: {result}")
    
    # 运行5秒自动模式
    print("\n运行5秒自动模式...")
    time.sleep(5)
    
    # 切换到手动模式
    result = switch_sim_mode("sim_002", "MANUAL", 500.0)
    print(f"切换结果: {result}")
    
    # 运行5秒手动模式
    print("\n运行5秒手动模式...")
    time.sleep(5)
    
    # 切换回自动模式
    result = switch_sim_mode("sim_002", "AUTO")
    print(f"切换结果: {result}")
    
    # 运行5秒自动模式
    print("\n运行5秒自动模式...")
    time.sleep(5)
    
    # 停止仿真
    result = stop_simulation("sim_002")
    print(f"停止结果: {result}")
    
    # 等待线程结束
    time.sleep(1)


def test_multiple_simulations():
    """测试多个仿真任务并行运行"""
    print("\n" + "="*60)
    print("测试3: 多个仿真任务并行运行")
    print("="*60)
    
    # 配方参数1
    recipe_params1 = {
        "target_temp": 45.0,
        "Kp": 18.0,
        "Ki": 0.4,
        "Kd": 0.0,
        "T_env": 25.0,
        "k_env": 0.02,
        "k_heater": 0.5,
        "C": 10.0
    }
    
    # 配方参数2
    recipe_params2 = {
        "target_temp": 55.0,
        "Kp": 22.0,
        "Ki": 0.6,
        "Kd": 0.0,
        "T_env": 25.0,
        "k_env": 0.02,
        "k_heater": 0.5,
        "C": 10.0
    }
    
    # 启动两个仿真任务
    result1 = start_simulation("sim_003", recipe_params1)
    result2 = start_simulation("sim_004", recipe_params2)
    print(f"仿真1启动结果: {result1}")
    print(f"仿真2启动结果: {result2}")
    
    # 运行8秒
    print("\n两个仿真任务并行运行8秒...")
    time.sleep(8)
    
    # 停止仿真1
    result1 = stop_simulation("sim_003")
    print(f"仿真1停止结果: {result1}")
    
    # 继续运行仿真2
    print("\n仿真2继续运行5秒...")
    time.sleep(5)
    
    # 停止仿真2
    result2 = stop_simulation("sim_004")
    print(f"仿真2停止结果: {result2}")
    
    # 等待线程结束
    time.sleep(1)


def test_temperature_control_accuracy():
    """测试温度控制精度"""
    print("\n" + "="*60)
    print("测试4: 温度控制精度测试")
    print("="*60)
    
    # 配方参数
    recipe_params = {
        "target_temp": 60.0,  # 目标温度60度
        "Kp": 25.0,           # 较强的PID参数
        "Ki": 0.8,
        "Kd": 0.0,
        "T_env": 25.0,
        "k_env": 0.02,
        "k_heater": 0.5,
        "C": 10.0
    }
    
    # 启动仿真
    result = start_simulation("sim_005", recipe_params)
    print(f"启动结果: {result}")
    
    # 运行30秒，观察温度控制效果
    print("\n运行30秒，观察温度控制效果...")
    time.sleep(30)
    
    # 停止仿真
    result = stop_simulation("sim_005")
    print(f"停止结果: {result}")
    
    # 显示统计信息
    print("\n=== 温度控制统计 ===")
    print(f"总温度数据点数: {len(mock_tdengine.temp_data)}")
    print(f"总日志数据点数: {len(mock_sqlite.log_data)}")
    
    # 等待线程结束
    time.sleep(1)


def main():
    """主测试函数"""
    print("\n" + "="*60)
    print("温控仿真服务测试")
    print("="*60)
    
    try:
        # 测试1: 基本温度控制仿真
        test_basic_simulation()
        
        # 测试2: 模式切换功能
        test_mode_switching()
        
        # 测试3: 多个仿真任务并行运行
        test_multiple_simulations()
        
        # 测试4: 温度控制精度测试
        test_temperature_control_accuracy()
        
        print("\n" + "="*60)
        print("所有测试完成！")
        print("="*60)
        
    except KeyboardInterrupt:
        print("\n\n测试被用户中断")
        # 停止所有仿真
        for sim_id in list(running_simulations.keys()):
            stop_simulation(sim_id)
    except Exception as e:
        print(f"\n\n测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()