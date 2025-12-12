from flask import Flask
from flask_cors import CORS
from flask_socketio import SocketIO
from app.models.models import db
from config import Config

# 初始化Flask应用
app = Flask(__name__)
app.config.from_object(Config)

# 初始化依赖组件
CORS(app, resources=r"/*")       # 解决跨域问题（前后端分离必需）
db.init_app(app)
socketio = SocketIO(app, cors_allowed_origins="*")  # 初始化SocketIO

# 测试路由（验证服务是否正常）
@app.route("/test", methods=["GET"])
def test():
    return {"code": 200, "msg": "后端服务启动成功！"}

if __name__ == "__main__":
    # 启动服务（默认端口5000，debug模式开启便于开发）
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)