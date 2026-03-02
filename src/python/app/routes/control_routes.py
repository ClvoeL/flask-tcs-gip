from flask import Blueprint, request, jsonify, current_app
from datetime import datetime
import time
import threading
from app import socketio, db_instance
from app.models.models import Recipe, RunLog
from app.models.thermal_model import ThermalChamberSimulator

# 重命名为db以保持代码一致性
db = db_instance

control_bp = Blueprint('control', __name__, url_prefix='/api/control')

# 全局变量
simulation_running = False
simulation_thread = None
current_recipe_id = None

# 使用专业的温控模型
thermal_simulator = ThermalChamberSimulator()


@control_bp.get('/status')
def get_status():
    global simulation_running, current_recipe_id
    
    return jsonify({
        "is_running": simulation_running,
        "current_temp": thermal_simulator.current_temp,
        "target_temp": thermal_simulator.target_temp,
        "current_power": thermal_simulator.current_power,
        "control_mode": thermal_simulator.control_mode,
        "recipe_id": current_recipe_id
    }), 200


def simulate_temperature():
    global simulation_running, current_recipe_id
    start_time = datetime.now()

    # 延迟导入app以避免循环导入
    from app import app

    while simulation_running:
        try:
            # 使用专业温控模型进行一步仿真计算
            simulation_result = thermal_simulator.step()
            
            # 从模拟器获取当前状态
            current_temp = simulation_result['current_temp']
            current_power = simulation_result['current_power']
            control_mode = simulation_result['control_mode']
            target_temp = thermal_simulator.target_temp

            # 推送实时数据（包含所有需要的字段，确保前端能正常更新）
            temp_data = {
                "temp": float(current_temp),  # 确保是浮点数格式
                "target_temp": float(target_temp),  # 确保是浮点数格式
                "current_power": float(current_power),
                "control_mode": control_mode,
                "time": datetime.now().strftime("%H:%M:%S"),
                "recipe_id": current_recipe_id
            }
            
            # 添加调试信息，确认事件发送
            print(f"发送temp_update事件: {temp_data}")
            socketio.emit('temp_update', temp_data)  # 发送事件给所有连接的客户端
            
            # 在终端输出实时数据，便于调试
            print(f"[{temp_data['time']}] 温度: {temp_data['temp']}°C, 目标温度: {temp_data['target_temp']}°C, 功率: {current_power}, 模式: {control_mode}")

            # 在应用上下文中写入日志
            with app.app_context():
                log = RunLog(
                    recipe_id=current_recipe_id,
                    current_temp=current_temp,
                    target_temp=target_temp,
                    current_power=current_power,
                    control_mode=control_mode,
                    timestamp=datetime.now(),
                    status="running"
                )
                db.session.add(log)
                db.session.commit()

            time.sleep(1)

        except Exception as e:
            print(f"模拟温度出错：{e}")
            simulation_running = False
            socketio.emit('simulation_error', {"error": str(e)})
            break

    # 模拟结束处理
    if current_recipe_id:
        with app.app_context():
            last_log = RunLog.query.filter_by(
                recipe_id=current_recipe_id,
                status="running"
            ).order_by(RunLog.timestamp.desc()).first()
            if last_log:
                last_log.status = "finished"
                db.session.commit()

    socketio.emit('simulation_finished', {
        "end_time": datetime.now().strftime("%H:%M:%S"),
        "total_duration": (datetime.now() - start_time).seconds,
        "final_temp": thermal_simulator.current_temp
    })


# 接口定义...（保持原逻辑不变）
@control_bp.post('/start')
def start_simulation():
    global simulation_running, simulation_thread, current_recipe_id

    if simulation_running:
        return jsonify({"error": "模拟已在运行中"}), 400

    data = request.json or {}
    recipe_id = data.get("recipe_id")
    custom_params = data.get("custom_params")

    if recipe_id:
        recipe = Recipe.query.get(recipe_id)
        if not recipe:
            return jsonify({"error": "配方不存在"}), 404
        
        # 设置模拟器完整参数（包括物理模型参数）
        thermal_simulator.target_temp = recipe.target_temp
        thermal_simulator.Kp = recipe.kp
        thermal_simulator.Ki = recipe.ki
        thermal_simulator.Kd = recipe.kd
        thermal_simulator.T_env = recipe.t_env
        thermal_simulator.k_env = recipe.k_env
        thermal_simulator.k_heater = recipe.k_heater
        thermal_simulator.C = recipe.c
        
        current_recipe_id = recipe_id
    elif custom_params:
        # 设置自定义完整参数（包括物理模型参数）
        thermal_simulator.target_temp = custom_params.get("target_temp", 50.0)
        thermal_simulator.Kp = custom_params.get("kp", 20.0)
        thermal_simulator.Ki = custom_params.get("ki", 0.5)
        thermal_simulator.Kd = custom_params.get("kd", 0.0)
        thermal_simulator.T_env = custom_params.get("env_temp", 25.0)
        thermal_simulator.k_env = custom_params.get("env_loss", 0.02)
        thermal_simulator.k_heater = custom_params.get("heater_eff", 0.5)
        thermal_simulator.C = custom_params.get("thermal_cap", 10.0)
        current_recipe_id = None
    else:
        return jsonify({"error": "缺少参数：recipe_id 或 custom_params"}), 400

    # 重置模拟器状态
    thermal_simulator.reset()
    
    simulation_running = True
    simulation_thread = threading.Thread(target=simulate_temperature, daemon=True)
    simulation_thread.start()

    return jsonify({
        "msg": "温控模拟已启动",
        "recipe_id": current_recipe_id,
        "target_temp": thermal_simulator.target_temp,
        "start_time": datetime.now().strftime("%H:%M:%S")
    }), 200


@control_bp.post('/stop')
def stop_simulation():
    global simulation_running, simulation_thread
    if not simulation_running:
        return jsonify({"error": "模拟未运行"}), 400

    simulation_running = False
    if simulation_thread and simulation_thread.is_alive():
        simulation_thread.join(timeout=2)

    return jsonify({
        "msg": "温控模拟已停止",
        "stop_time": datetime.now().strftime("%H:%M:%S"),
        "current_temp": thermal_simulator.current_temp
    }), 200


@control_bp.post('/mode')
def set_mode():
    global simulation_running
    if not simulation_running:
        return jsonify({"error": "模拟未运行"}), 400

    data = request.json or {}
    mode = data.get("mode", "AUTO")
    power = data.get("power", 0.0)

    if mode not in ["AUTO", "MANUAL"]:
        return jsonify({"error": "无效的控制模式"}), 400

    # 使用温控模型设置模式和功率
    thermal_simulator.set_mode(mode, manual_power=power)

    return jsonify({
        "msg": f"切换为{mode}模式成功",
        "mode": mode,
        "power": thermal_simulator.current_power
    }), 200


@control_bp.post('/switch-recipe')
def switch_recipe():
    """
    切换配方API：切换到新配方并重置温控模型状态
    解决配方切换时当前温度无法重置的问题
    """
    global simulation_running, current_recipe_id
    
    data = request.json or {}
    recipe_id = data.get("recipe_id")
    custom_params = data.get("custom_params")
    
    if not recipe_id and not custom_params:
        return jsonify({"error": "缺少参数：recipe_id 或 custom_params"}), 400
    
    if recipe_id:
        recipe = Recipe.query.get(recipe_id)
        if not recipe:
            return jsonify({"error": "配方不存在"}), 404
        
        # 设置新配方参数
        thermal_simulator.target_temp = recipe.target_temp
        thermal_simulator.Kp = recipe.kp
        thermal_simulator.Ki = recipe.ki
        thermal_simulator.Kd = recipe.kd
        thermal_simulator.T_env = recipe.t_env
        thermal_simulator.k_env = recipe.k_env
        thermal_simulator.k_heater = recipe.k_heater
        thermal_simulator.C = recipe.c
        
        current_recipe_id = recipe_id
    elif custom_params:
        # 设置自定义参数
        thermal_simulator.target_temp = custom_params.get("target_temp", 50.0)
        thermal_simulator.Kp = custom_params.get("kp", 20.0)
        thermal_simulator.Ki = custom_params.get("ki", 0.5)
        thermal_simulator.Kd = custom_params.get("kd", 0.0)
        thermal_simulator.T_env = custom_params.get("env_temp", 25.0)
        thermal_simulator.k_env = custom_params.get("env_loss", 0.02)
        thermal_simulator.k_heater = custom_params.get("heater_eff", 0.5)
        thermal_simulator.C = custom_params.get("thermal_cap", 10.0)
        
        current_recipe_id = None
    
    # 重置温控模型状态，确保当前温度回到环境温度
    thermal_simulator.reset()
    
    return jsonify({
        "msg": "配方切换成功",
        "recipe_id": current_recipe_id,
        "target_temp": thermal_simulator.target_temp,
        "current_temp": thermal_simulator.current_temp,
        "reset_time": datetime.now().strftime("%H:%M:%S")
    }), 200
