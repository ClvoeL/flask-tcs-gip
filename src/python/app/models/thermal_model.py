# backend/models/thermal_model.py
import time


class ThermalChamberSimulator:
    """
    抽离自 modbus_thermal_simulator 的核心温控模型
    功能：仅负责温度仿真计算，支持 AUTO(PID自动控温) / MANUAL(手动调功率) 双模式
    所有参数与设想书「配方参数(device_id=3)」完全对应
    """

    def __init__(self):
        # 1. 温控物理模型参数（你的配方参数：环境温度/散热系数/加热效率/热容）
        self.T_env = 25.0  # 环境温度
        self.k_env = 0.02  # 散热系数
        self.k_heater = 0.5  # 加热效率
        self.C = 10.0  # 热容
        # 2. PID控制器参数（你的配方核心参数）
        self.Kp = 20.0
        self.Ki = 0.5
        self.Kd = 0.0
        # 3. 仿真核心变量
        self.target_temp = 40.0  # 目标温度
        self.current_temp = 25.0  # 当前温度（初始=环境温度）
        self.current_power = 0.0  # 当前加热功率 (0~1000，对应0~100%)
        self.control_mode = "AUTO"  # 模式：AUTO/PID 自动，MANUAL 手动
        # PID内部缓存（无需修改，原项目逻辑）
        self._pid_integral = 0.0
        self._pid_prev_error = 0.0
        self._dt = 1.0  # 仿真步长：固定1秒（你的设想书：每秒1条温度数据）

    def set_params(self, params):
        """
        ✅ 核心接口1：设置配方参数（从你的配方管理模块传入）
        params = {
            "target_temp": 40.0, "Kp":20.0, "Ki":0.5, "Kd":0.0,
            "T_env":25.0, "k_env":0.02, "k_heater":0.5, "C":10.0
        }
        """
        self.target_temp = params.get("target_temp", self.target_temp)
        self.Kp = params.get("Kp", self.Kp)
        self.Ki = params.get("Ki", self.Ki)
        self.Kd = params.get("Kd", self.Kd)
        self.T_env = params.get("T_env", self.T_env)
        self.k_env = params.get("k_env", self.k_env)
        self.k_heater = params.get("k_heater", self.k_heater)
        self.C = params.get("C", self.C)

    def set_mode(self, mode, manual_power=0.0):
        """
        ✅ 核心接口2：切换模式（你的设想书核心需求）
        :param mode: "AUTO" 自动PID控温 / "MANUAL" 手动控功率
        :param manual_power: 手动模式下的加热功率 (0~1000)
        """
        self.control_mode = mode
        if mode == "MANUAL":
            self.current_power = max(0.0, min(manual_power, 1000.0))  # 功率限幅0~1000

    def pid_calculate(self):
        """原项目PID控制器核心逻辑，自动模式下计算加热功率"""
        error = self.target_temp - self.current_temp
        self._pid_integral += error * self._dt
        derivative = (error - self._pid_prev_error) / self._dt
        power = self.Kp * error + self.Ki * self._pid_integral + self.Kd * derivative
        self._pid_prev_error = error
        return max(0.0, min(power, 1000.0))  # 功率限幅0~1000

    def step(self):
        """
        ✅ 核心接口3：计算【下一秒的实时温度】（核心中的核心！）
        调用一次 = 仿真1秒，返回当前温度、功率 → 你的项目每秒调用一次即可
        复用原项目 plant.py 的一阶热平衡方程 step(dt) 核心逻辑，完全无修改
        """
        # 1. 自动模式：PID计算功率；手动模式：用已设置的固定功率
        if self.control_mode == "AUTO":
            self.current_power = self.pid_calculate()

        # 2. 一阶热平衡方程：计算温度变化（原项目核心，无修改）
        heat_input = self.k_heater * self.current_power
        heat_loss = self.k_env * (self.current_temp - self.T_env)
        d_temp = (heat_input - heat_loss) * self._dt / self.C
        self.current_temp += d_temp
        self.current_temp = max(0.0, self.current_temp)  # 温度最低0℃

        # 3. 返回仿真结果：供你的项目存储/推送
        return {
            "current_temp": round(self.current_temp, 2),
            "target_temp": round(self.target_temp, 2),
            "current_power": round(self.current_power, 2),
            "control_mode": self.control_mode,
            "timestamp": int(time.time())
        }

    def reset(self):
        """重置仿真：温度回到环境温度，功率归零，PID缓存清空"""
        self.current_temp = self.T_env
        self.current_power = 0.0
        self._pid_integral = 0.0
        self._pid_prev_error = 0.0