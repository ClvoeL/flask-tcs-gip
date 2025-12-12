# src/python/app/models/models.py
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Recipe(db.Model):
    """配方表：存储预设的温控参数"""
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), unique=True, nullable=False)  # 配方名称（唯一）
    target_temp = db.Column(db.Float, nullable=False)  # 目标温度（℃）
    duration = db.Column(db.Integer, nullable=False)  # 持续时间（秒）
    heating_rate = db.Column(db.Float, nullable=False)  # 升温速率（℃/s）
    create_time = db.Column(db.DateTime, default=datetime.now)  # 创建时间

    def to_dict(self):
        """转换为字典，方便前端JSON序列化"""
        return {
            "id": self.id,
            "name": self.name,
            "target_temp": self.target_temp,
            "duration": self.duration,
            "heating_rate": self.heating_rate,
            "create_time": self.create_time.strftime("%Y-%m-%d %H:%M")
        }

class RunLog(db.Model):
    """运行日志表：记录每次温控过程的实时数据"""
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    recipe_id = db.Column(db.Integer, db.ForeignKey('recipe.id'))  # 关联的配方ID
    current_temp = db.Column(db.Float, nullable=False)  # 当前温度
    timestamp = db.Column(db.DateTime, default=datetime.now)  # 记录时间
    status = db.Column(db.String(20), default="running")  # 状态：running/finished/error

    def to_dict(self):
        return {
            "id": self.id,
            "recipe_id": self.recipe_id,
            "current_temp": self.current_temp,
            "timestamp": self.timestamp.strftime("%H:%M:%S"),
            "status": self.status
        }