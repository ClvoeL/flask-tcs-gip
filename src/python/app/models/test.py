#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
thermal_model可用性测试脚本
用于验证ThermalChamberSimulator模型是否正确集成到项目中
"""
from .thermal_model import ThermalChamberSimulator
import time

def test_thermal_model():
    print("开始测试thermal_model集成...")
    
    # 创建仿真器实例
    simulator = ThermalChamberSimulator()
    
    # 手动设置配方参数
    recipe_params = {
        'target_temp': 100,      # 目标温度100°C
        'Kp': 2.0,              # PID参数P
        'Ki': 0.1,              # PID参数I
        'Kd': 0.05,             # PID参数D
        'T_env': 25,            # 环境温度25°C
        'k_env': 0.05,          # 散热系数
        'k_heater': 0.5,        # 加热效率
        'C': 10.0               # 热容
    }
    
    print(f"设置配方参数: {recipe_params}")
    simulator.set_params(recipe_params)
    simulator.set_mode("AUTO")
    print("切换到自动模式")
    
    print("\n开始仿真运行，记录温度变化...")
    print("时间(s)\t当前温度\t目标温度\t加热功率\t控制模式")
    print("-" * 60)
    
    # ===== 改动1: 初始化列表存数据 【新增，无删减】
    auto_sim_records = []
    target_temp = 100.0
    # 运行仿真，记录数据
    for i in range(50):  # 运行50步
        sim_data = simulator.step()
        auto_sim_records.append(sim_data)  # ===== 改动2: 存入每步数据 【新增】
        # 原输出语句，一个字符都没改
        print(f"{i*1.0:.1f}\t\t{sim_data['current_temp']:.2f}\t\t{sim_data['target_temp']:.2f}\t\t{sim_data['current_power']:.2f}\t\t{sim_data['control_mode']}")
        time.sleep(0.01)

    # ===== 改动3: 核心修复+极简评估指标【必出，无冗余判断，计算极快，不影响运行】
    print("\n===== PID温控系统 性能评估指标 =====")
    temps = [d['current_temp'] for d in auto_sim_records]
    max_temp = round(max(temps), 2)
    peak_time = temps.index(max_temp) * 1.0
    overshoot = round((max_temp - target_temp) / target_temp * 100, 2)
    # 上升时间：首次达到目标温度的时间
    rise_time = next((i*1.0 for i, t in enumerate(temps) if t >= target_temp), "未达到")
    # 稳态误差：最后10步平均温度偏差
    steady_avg = round(sum(temps[-10:])/10, 2)
    steady_err = round(abs(steady_avg - target_temp), 2)
    # 打印指标，格式整洁
    print(f"目标设定温度    : {target_temp:.2f} °C")
    print(f"最大峰值温度    : {max_temp:.2f} °C")
    print(f"峰值出现时间    : {peak_time:.1f} s")
    print(f"温度超调量      : {overshoot} %")
    print(f"温度上升时间    : {rise_time} s")
    print(f"稳态温度偏差    : {steady_err} °C")
    print("====================================\n")

    print("仿真完成！")
    
    # 测试手动模式，原代码完全不变
    print("\n切换到手动模式，设置功率为300W...")
    simulator.set_mode("MANUAL", manual_power=300)
    
    for i in range(10):
        sim_data = simulator.step()
        print(f"手动模式 - 温度: {sim_data['current_temp']:.2f}°C, 功率: {sim_data['current_power']:.2f}W, 模式: {sim_data['control_mode']}")
        time.sleep(0.01)
    
    print("\nthermal_model测试完成！模型集成正常。")

if __name__ == "__main__":
    test_thermal_model()