from flask import Blueprint, request, jsonify, current_app
from datetime import datetime
import time
import math
import threading
from app import socketio, db
from app.models.models import Recipe, RunLog

control_bp = Blueprint('control', __name__, url_prefix='/api/control')

# 全局变量
simulation_running = False
simulation_thread = None
current_temp = 25.0
target_temp = 50.0
current_recipe_id = None
current_power = 0.0
control_mode = "AUTO"


def simulate_temperature():
    global current_temp, simulation_running
    start_time = datetime.now()

    # 延迟导入app以避免循环导入
    from app import app

    while simulation_running:
        try:
            tau = 20
            delta = target_temp - current_temp
            if abs(delta) > 0.1:
                current_temp += delta * (1 - math.exp(-1 / tau))
                current_temp = round(current_temp, 1)
            else:
                current_temp += (0.1 - (0.2 * time.time() % 1))
                current_temp = round(current_temp, 1)

            # 推送实时数据
            socketio.emit('temp_update', {
                "temp": current_temp,
                "target_temp": target_temp,
                "time": datetime.now().strftime("%H:%M:%S"),
                "recipe_id": current_recipe_id
            })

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
        "final_temp": current_temp
    })


# 接口定义...（保持原逻辑不变）
@control_bp.post('/start')
def start_simulation():
    global simulation_running, simulation_thread, target_temp, current_recipe_id, current_temp

    if simulation_running:
        return jsonify({"error": "模拟已在运行中"}), 400

    data = request.json or {}
    recipe_id = data.get("recipe_id")
    custom_params = data.get("custom_params")

    if recipe_id:
        recipe = Recipe.query.get(recipe_id)
        if not recipe:
            return jsonify({"error": "配方不存在"}), 404
        target_temp = recipe.target_temp
        current_recipe_id = recipe_id
    elif custom_params:
        target_temp = custom_params.get("target_temp", 50.0)
        current_recipe_id = None
    else:
        return jsonify({"error": "缺少参数：recipe_id 或 custom_params"}), 400

    current_temp = 25.0
    simulation_running = True
    simulation_thread = threading.Thread(target=simulate_temperature, daemon=True)
    simulation_thread.start()

    return jsonify({
        "msg": "温控模拟已启动",
        "recipe_id": current_recipe_id,
        "target_temp": target_temp,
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
        "current_temp": current_temp
    }), 200


@control_bp.get('/status')
def get_status():
    global simulation_running, current_temp, target_temp, current_recipe_id
    return jsonify({
        "is_running": simulation_running,
        "current_temp": current_temp,
        "target_temp": target_temp,
        "current_recipe_id": current_recipe_id,
        "last_update": datetime.now().strftime("%H:%M:%S")
    }), 200


@control_bp.post('/mode')
def set_mode():
    global simulation_running, current_power, control_mode
    if not simulation_running:
        return jsonify({"error": "模拟未运行"}), 400

    data = request.json or {}
    mode = data.get("mode", "AUTO")
    power = data.get("power", 0.0)

    if mode not in ["AUTO", "MANUAL"]:
        return jsonify({"error": "无效的控制模式"}), 400

    control_mode = mode
    if mode == "MANUAL":
        current_power = max(0.0, min(power, 1000.0))

    return jsonify({
        "msg": f"切换为{mode}模式成功",
        "mode": mode,
        "power": current_power
    }), 200