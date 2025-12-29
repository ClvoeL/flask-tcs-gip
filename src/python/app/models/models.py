from app import db
from datetime import datetime


class Recipe(db.Model):
    """
    配方模型 - 存储温控配方参数
    对应设想书中「配方管理模块」的配方参数存储需求
    """
    __tablename__ = 'recipes'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)  # 配方名称
    target_temp = db.Column(db.Float, nullable=False)  # 目标温度
    duration = db.Column(db.Integer, nullable=False)  # 持续时间(秒)
    heating_rate = db.Column(db.Float, nullable=False)  # 升温速率

    # 设想书中提到的配方参数
    kp = db.Column(db.Float, default=20.0)  # PID参数P
    ki = db.Column(db.Float, default=0.5)   # PID参数I
    kd = db.Column(db.Float, default=0.0)   # PID参数D
    env_temp = db.Column(db.Float, default=25.0)  # 环境温度
    env_loss = db.Column(db.Float, default=0.02)  # 散热系数
    heater_eff = db.Column(db.Float, default=0.5)  # 加热效率
    thermal_cap = db.Column(db.Float, default=10.0)  # 热容

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """转换为字典格式，便于API返回"""
        return {
            'id': self.id,
            'name': self.name,
            'target_temp': self.target_temp,
            'duration': self.duration,
            'heating_rate': self.heating_rate,
            'kp': self.kp,
            'ki': self.ki,
            'kd': self.kd,
            'env_temp': self.env_temp,
            'env_loss': self.env_loss,
            'heater_eff': self.heater_eff,
            'thermal_cap': self.thermal_cap,
            'created_at': self.created_at.isoformat()
        }

    def __repr__(self):
        return f'<Recipe {self.name}>'


class RunLog(db.Model):
    """
    运行日志模型 - 存储仿真运行过程数据
    对应设想书中「时序数据存储模块」和「日志与回放模块」的需求
    """
    __tablename__ = 'run_logs'

    id = db.Column(db.Integer, primary_key=True)
    recipe_id = db.Column(db.Integer, db.ForeignKey('recipes.id'), nullable=True)  # 关联配方
    current_temp = db.Column(db.Float, nullable=False)  # 当前温度
    target_temp = db.Column(db.Float)  # 目标温度
    current_power = db.Column(db.Float)  # 当前功率
    control_mode = db.Column(db.String(20), default="AUTO")  # 控制模式: AUTO/MANUAL
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)  # 时间戳
    status = db.Column(db.String(20), default="running")  # 状态: running/finished
    session_id = db.Column(db.String(100))  # 会话ID，用于区分不同仿真会话

    def to_dict(self):
        """转换为字典格式"""
        return {
            'id': self.id,
            'recipe_id': self.recipe_id,
            'current_temp': self.current_temp,
            'target_temp': self.target_temp,
            'current_power': self.current_power,
            'control_mode': self.control_mode,
            'timestamp': self.timestamp.isoformat(),
            'status': self.status,
            'session_id': self.session_id
        }

    def __repr__(self):
        return f'<RunLog {self.id} - {self.current_temp}°C>'