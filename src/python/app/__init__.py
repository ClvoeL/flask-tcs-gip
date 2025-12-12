# src/python/app/__init__.py
import random
import time
from threading import Thread
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO
from flask_cors import CORS
from .routes.recipe_routes import recipe_bp  # 用 . 表示当前app包
from .routes.control_routes import control_bp

# 初始化Flask应用
app = Flask(__name__)
app.config.from_object('app.config.Config')  # 因为config是app包下的模块

# 初始化依赖
CORS(app)
db = SQLAlchemy(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# 注册路由蓝图
app.register_blueprint(recipe_bp)
app.register_blueprint(control_bp)



socketio = SocketIO(app, cors_allowed_origins="http://localhost:5173")


# 模拟温度采集线程（实际项目可替换为硬件接口）
def temp_monitor():
    """模拟实时温度变化，每1秒推送一次"""
    current_temp = 25.0  # 初始温度
    while True:
        # 模拟温度波动（实际项目中这里会读取硬件传感器数据）
        current_temp += random.uniform(-0.5, 0.8)
        current_temp = round(current_temp, 1)

        # 推送温度数据到前端（事件名：'temp_update'）
        socketio.emit('temp_update', {
            "temp": current_temp,
            "time": time.strftime("%H:%M:%S")
        })

        # 每1秒推送一次
        socketio.sleep(1)


# 当前端连接SocketIO时，启动温度监控线程
@socketio.on('connect')
def handle_connect():
    print("前端已连接")
    # 启动温度监控线程（确保只启动一次）
    if not hasattr(temp_monitor, 'started'):
        Thread(target=temp_monitor, daemon=True).start()
        temp_monitor.started = True