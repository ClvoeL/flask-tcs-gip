from app.models.models import db
from config import Config
import os

# 初始化Flask应用并绑定数据库
from flask import Flask
app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# 创建所有数据库表
with app.app_context():
    db.create_all()
    print("数据库表（Recipe、RunLog）创建成功！")
    print(f"数据库文件路径：{Config.SQLALCHEMY_DATABASE_URI}")