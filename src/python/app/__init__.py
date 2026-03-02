# 解决「未解析的引用app」的核心文件，所有模块都从这里导入app/db
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_socketio import SocketIO
import os

# 全局初始化数据库对象，所有模型共用
db_instance = SQLAlchemy()

# 创建SocketIO实例，配置心跳参数解决连接超时问题
socketio = SocketIO(
    cors_allowed_origins="*",
    ping_timeout=60,  # 心跳超时时间60秒
    ping_interval=25,  # 心跳间隔25秒
    async_mode='threading',  # 使用线程模式
    logger=True,  # 启用日志
    engineio_logger=True  # 启用EngineIO日志
)

def create_app():
    """Flask应用工厂模式：创建并配置app实例，核心规范"""
    app = Flask(__name__)
    # 加载配置文件
    app.config.from_object('config.Config')
    # 解决跨域问题（前端Vue调用后端必备）
    CORS(app, supports_credentials=True)
    # 初始化数据库
    db_instance.init_app(app)
    # 初始化socketio
    socketio.init_app(app)

    # 注册路由蓝图：配方管理+仿真控制+用户管理
    from app.routes.recipe_routes import recipe_bp
    from app.routes.control_routes import control_bp
    from app.routes.user_routes import user_bp
    app.register_blueprint(recipe_bp, url_prefix='/api/recipe')  # 配方接口前缀
    app.register_blueprint(control_bp, url_prefix='/api/control')# 仿真接口前缀
    app.register_blueprint(user_bp, url_prefix='/api/user')    # 用户接口前缀

    return app

# 创建全局app实例，供其他模块导入使用，彻底解决引用报错
app = create_app()

# 导入数据库模型，确保创建表时能识别
with app.app_context():
    from app.models import models

# 导出必要的对象
__all__ = ['app', 'db_instance', 'socketio']