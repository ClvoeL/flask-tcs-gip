# src/python/app/services/simulation_service.py
from app.models.thermal_model import ThermalChamberSimulator
from app.db import tdengine_conn  # 你db目录里的时序库连接
from app.db import sqlite_conn   # 你db目录里的SQLite连接
import threading
import time

# 全局字典：管理所有运行中的仿真任务（key: 仿真ID，value: 模型实例+线程）
running_simulations = {}

def start_simulation(sim_id, recipe_params):
    """启动仿真任务：传仿真ID+配方参数"""
    # 1. 初始化温控模型
    simulator = ThermalChamberSimulator()
    simulator.set_params(recipe_params)
    simulator.set_mode("AUTO")  # 默认自动模式

    # 2. 启动独立线程运行仿真（避免阻塞Flask主线程）
    def sim_thread():
        while sim_id in running_simulations:
            # 计算下一秒温度
            sim_data = simulator.step()
            # 3. 把数据存到数据库（时序库存温度，SQLite存日志）
            tdengine_conn.insert_temp_data(sim_id, sim_data)
            sqlite_conn.log_sim_data(sim_id, sim_data)
            # 4. 这里后续对接MQTT，把sim_data推给前端
            time.sleep(1)  # 每秒1次

    thread = threading.Thread(target=sim_thread)
    running_simulations[sim_id] = {"simulator": simulator, "thread": thread}
    thread.start()
    return {"code": 0, "msg": "仿真启动成功", "sim_id": sim_id}

def stop_simulation(sim_id):
    """停止仿真任务"""
    if sim_id in running_simulations:
        running_simulations.pop(sim_id)
        return {"code": 0, "msg": "仿真停止成功"}
    return {"code": 1, "msg": "仿真任务不存在"}

def switch_sim_mode(sim_id, mode, manual_power=0.0):
    """切换仿真模式（自动/手动）"""
    if sim_id in running_simulations:
        simulator = running_simulations[sim_id]["simulator"]
        simulator.set_mode(mode, manual_power)
        return {"code": 0, "msg": f"切换为{mode}模式成功"}
    return {"code": 1, "msg": "仿真任务不存在"}