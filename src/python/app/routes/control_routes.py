from flask import Blueprint, request, jsonify
from flask_socketio import emit
import time
import math
import threading
from datetime import datetime
from app.models.models import db, Recipe, RunLog

# 定义控制模块蓝图，接口前缀：/api/control
control_bp = Blueprint('control', __name__, url_prefix='/api/control')

# 全局变量：控制模拟状态（线程安全）
simulation_running = False
simulation_thread = None
current_temp = 25.0  # 初始温度（室温）
target_temp = 50.0  # 默认目标温度
current_recipe_id = None  # 当前运行的配方ID


# 温度模拟核心函数（模拟温控箱升温/稳态过程）
def simulate_temperature():
    """
    模拟温度变化过程：
    - 指数趋近目标温度，模拟真实温控的升温特性
    - 每1秒生成一次温度数据，推送到前端并写入数据库
    """
    global current_temp, simulation_running
    start_time = datetime.now()

    while simulation_running:
        try:
            # 核心模拟逻辑：指数升温（τ=时间常数，控制升温速度）
            tau = 20  # 时间常数，可根据配方参数调整
            delta = target_temp - current_temp
            if abs(delta) > 0.1:  # 未达到目标温度，继续升温
                current_temp += delta * (1 - math.exp(-1 / tau))
                current_temp = round(current_temp, 1)  # 保留1位小数
            else:  # 达到稳态，小幅波动
                current_temp += (0.1 - (0.2 * time.time() % 1))  # 微小波动
                current_temp = round(current_temp, 1)

            # 1. 推送实时温度到前端（SocketIO事件：temp_update）
            socketio.emit('temp_update', {
                "temp": current_temp,
                "target_temp": target_temp,
                "time": datetime.now().strftime("%H:%M:%S"),
                "recipe_id": current_recipe_id
            })

            # 2. 写入运行日志到数据库
            log = RunLog(
                recipe_id=current_recipe_id,
                current_temp=current_temp,
                timestamp=datetime.now(),
                status="running"
            )
            db.session.add(log)
            db.session.commit()

            # 每1秒更新一次（模拟实时采集）
            time.sleep(1)

        except Exception as e:
            print(f"模拟温度出错：{e}")
            simulation_running = False
            socketio.emit('simulation_error', {"error": str(e)})
            break

    # 模拟结束，更新最后一条日志状态
    if current_recipe_id:
        last_log = RunLog.query.filter_by(recipe_id=current_recipe_id, status="running").order_by(
            RunLog.timestamp.desc()).first()
        if last_log:
            last_log.status = "finished"
            db.session.commit()

    # 推送模拟结束事件
    socketio.emit('simulation_finished', {
        "end_time": datetime.now().strftime("%H:%M:%S"),
        "total_duration": (datetime.now() - start_time).seconds,
        "final_temp": current_temp
    })


# ------------------- 接口定义 -------------------
# 1. 启动温控模拟（POST）
@control_bp.post('/start')
def start_simulation():
    global simulation_running, simulation_thread, target_temp, current_recipe_id, current_temp

    # 禁止重复启动
    if simulation_running:
        return jsonify({"error": "模拟已在运行中"}), 400

    # 获取前端参数（优先用配方ID，无则用自定义参数）
    data = request.json or {}
    recipe_id = data.get("recipe_id")
    custom_params = data.get("custom_params")  # 自定义参数：target_temp/duration/heating_rate

    # 初始化参数
    if recipe_id:
        # 从配方表读取参数
        recipe = Recipe.query.get(recipe_id)
        if not recipe:
            return jsonify({"error": "配方不存在"}), 404
        target_temp = recipe.target_temp
        current_recipe_id = recipe_id
    elif custom_params:
        # 使用自定义参数
        target_temp = custom_params.get("target_temp", 50.0)
        current_recipe_id = None
    else:
        return jsonify({"error": "缺少参数：recipe_id 或 custom_params"}), 400

    # 重置当前温度为室温
    current_temp = 25.0

    # 启动模拟线程（守护线程，避免阻塞Flask主线程）
    simulation_running = True
    simulation_thread = threading.Thread(target=simulate_temperature, daemon=True)
    simulation_thread.start()

    return jsonify({
        "msg": "温控模拟已启动",
        "recipe_id": current_recipe_id,
        "target_temp": target_temp,
        "start_time": datetime.now().strftime("%H:%M:%S")
    }), 200


# 2. 停止温控模拟（POST）
@control_bp.post('/stop')
def stop_simulation():
    global simulation_running, simulation_thread
    if not simulation_running:
        return jsonify({"error": "模拟未运行"}), 400

    # 停止模拟
    simulation_running = False
    # 等待线程结束（最多等2秒）
    if simulation_thread and simulation_thread.is_alive():
        simulation_thread.join(timeout=2)

    return jsonify({
        "msg": "温控模拟已停止",
        "stop_time": datetime.now().strftime("%H:%M:%S"),
        "current_temp": current_temp
    }), 200


# 3. 获取当前控制状态（GET）
@control_bp.get('/status')
def get_status():
    return jsonify({
        "is_running": simulation_running,
        "current_temp": current_temp,
        "target_temp": target_temp,
        "current_recipe_id": current_recipe_id,
        "last_update": datetime.now().strftime("%H:%M:%S")
    }), 200