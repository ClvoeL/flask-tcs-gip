import os

# 项目根目录
BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
DB_DIR = os.path.join(BASE_DIR, 'app', 'db')

# 确保数据库目录存在
os.makedirs(DB_DIR, exist_ok=True)


class Config:
    # SQLite数据库配置
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(DB_DIR, 'tcs_platform.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "tcs_platform_2026"
