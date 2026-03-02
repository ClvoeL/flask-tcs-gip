import os

# 项目根目录
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# 数据库文件路径（统一使用src/python/tcs_platform.db）
DB_PATH = os.path.join(BASE_DIR, 'tcs_platform.db')

# 确保目录存在
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)


class Config:
    # SQLite数据库配置
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DB_PATH}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "tcs_platform_2026"
