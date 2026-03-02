"""
仿真服务模块
管理温度控制仿真任务，协调模型、数据库和WebSocket通信
"""
from app.models.thermal_model import ThermalChamberSimulator
from app.db.tdengine_conn import tdengine_conn
from app.db.sqlite_conn import sqlite_conn
from app import socketio
import threading
import time
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 全局字典：管理所有运行中的仿真任务（key: 仿真ID，value: 模型实例+线程）
running_simulations = {}

def start_simulation(sim_id, recipe_params):
    """启动仿真任务：传仿真ID+配方参数"""
    try:
        logger.info(f"启动仿真任务: {sim_id}")
        
        # 1. 初始化温控模型
        simulator = ThermalChamberSimulator()
        simulator.set_params(recipe_params)
        simulator.set_mode("AUTO")  # 默认自动模式

        # 2. 启动独立线程运行仿真（避免阻塞Flask主线程）
        def sim_thread():
            step_count = 0
            while sim_id in running_simulations:
                try:
                    step_count += 1
                    # 计算下一秒温度
                    sim_data = simulator.step()
                    
                    # 3. 把数据存到数据库（时序库存温度，SQLite存日志）
                    tdengine_conn.insert_temp_data(sim_id, sim_data)
                    sqlite_conn.log_sim_data(sim_id, sim_data)
                    
                    # 4. 通过WebSocket推送给前端
                    temp_update_data = {
                        'sim_id': sim_id,
                        'temp': sim_data['current_temp'],
                        'target_temp': sim_data['target_temp'],
                        'current_power': sim_data['current_power'],
                        'control_mode': sim_data['control_mode'],
                        'time': time.strftime('%H:%M:%S'),
                        'step': step_count
                    }
                    socketio.emit('temp_update', temp_update_data)
                    logger.debug(f"发送温度更新: {temp_update_data}")
                    
                    time.sleep(1)  # 每秒1次
                except Exception as e:
                    logger.error(f"仿真线程错误: {e}")
                    break

        thread = threading.Thread(target=sim_thread)
        running_simulations[sim_id] = {"simulator": simulator, "thread": thread}
        thread.start()
        
        logger.info(f"仿真任务 {sim_id} 启动成功")
        return {"code": 0, "msg": "仿真启动成功", "sim_id": sim_id}
    except Exception as e:
        logger.error(f"启动仿真失败: {e}")
        return {"code": 1, "msg": f"启动仿真失败: {e}"}

def stop_simulation(sim_id):
    """停止仿真任务"""
    try:
        logger.info(f"停止仿真任务: {sim_id}")
        
        if sim_id in running_simulations:
            running_simulations.pop(sim_id)
            logger.info(f"仿真任务 {sim_id} 已停止")
            return {"code": 0, "msg": "仿真停止成功"}
        
        logger.warning(f"仿真任务 {sim_id} 不存在")
        return {"code": 1, "msg": "仿真任务不存在"}
    except Exception as e:
        logger.error(f"停止仿真失败: {e}")
        return {"code": 1, "msg": f"停止仿真失败: {e}"}

def switch_sim_mode(sim_id, mode, manual_power=0.0):
    """切换仿真模式（自动/手动）"""
    try:
        logger.info(f"切换仿真模式: {sim_id} -> {mode}")
        
        if sim_id in running_simulations:
            simulator = running_simulations[sim_id]["simulator"]
            simulator.set_mode(mode, manual_power)
            logger.info(f"仿真任务 {sim_id} 已切换为 {mode} 模式")
            if mode == "MANUAL":
                logger.info(f"手动功率设置为: {manual_power}W")
            return {"code": 0, "msg": f"切换为{mode}模式成功"}
        
        logger.warning(f"仿真任务 {sim_id} 不存在")
        return {"code": 1, "msg": "仿真任务不存在"}
    except Exception as e:
        logger.error(f"切换模式失败: {e}")
        return {"code": 1, "msg": f"切换模式失败: {e}"}

def get_simulation_status(sim_id):
    """获取仿真任务状态"""
    try:
        if sim_id in running_simulations:
            simulator = running_simulations[sim_id]["simulator"]
            return {
                "code": 0,
                "sim_id": sim_id,
                "is_running": True,
                "current_temp": simulator.current_temp,
                "target_temp": simulator.target_temp,
                "current_power": simulator.current_power,
                "control_mode": simulator.control_mode
            }
        return {
            "code": 1,
            "sim_id": sim_id,
            "is_running": False,
            "msg": "仿真任务不存在"
        }
    except Exception as e:
        logger.error(f"获取仿真状态失败: {e}")
        return {
            "code": 1,
            "sim_id": sim_id,
            "is_running": False,
            "msg": f"获取状态失败: {e}"
        }

def get_all_running_simulations():
    """获取所有运行中的仿真任务"""
    try:
        running_sims = []
        for sim_id, sim_info in running_simulations.items():
            simulator = sim_info["simulator"]
            running_sims.append({
                "sim_id": sim_id,
                "current_temp": simulator.current_temp,
                "target_temp": simulator.target_temp,
                "current_power": simulator.current_power,
                "control_mode": simulator.control_mode
            })
        return {
            "code": 0,
            "count": len(running_sims),
            "simulations": running_sims
        }
    except Exception as e:
        logger.error(f"获取运行中仿真列表失败: {e}")
        return {
            "code": 1,
            "count": 0,
            "simulations": [],
            "msg": f"获取列表失败: {e}"
        }

def get_simulation_history(sim_id, start_time=None, end_time=None, limit=100):
    """获取仿真历史数据"""
    try:
        history = tdengine_conn.get_temp_history(sim_id, start_time, end_time, limit)
        return {
            "code": 0,
            "sim_id": sim_id,
            "count": len(history),
            "data": history
        }
    except Exception as e:
        logger.error(f"获取仿真历史失败: {e}")
        return {
            "code": 1,
            "sim_id": sim_id,
            "count": 0,
            "data": [],
            "msg": f"获取历史失败: {e}"
        }