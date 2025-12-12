import os

# 项目根目录（自动获取，无需手动修改）
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_DIR = os.path.join(BASE_DIR, 'app', 'db')

class Config:
    # 数据库配置：SQLite数据库文件存储在src/python目录下，名称为tcs_platform.db
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(DB_DIR, 'tcs_platform.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # 关闭SQLAlchemy的修改跟踪（减少资源占用）
    SECRET_KEY = "tcs_platform_2026"        # Flask-SocketIO和Session需要的密钥