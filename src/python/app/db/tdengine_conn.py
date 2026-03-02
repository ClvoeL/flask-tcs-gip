"""
TDengine时序数据库连接模块
专门用于存储温度等时序数据
"""
import time

# 延迟导入taos模块，避免缺少模块时无法启动
taos = None
try:
    import taos
    print("TDengine模块导入成功")
except ImportError:
    print("TDengine模块未安装，将使用模拟模式")


class TDengineConnection:
    def __init__(self, host='localhost', port=6030, user='root', password='taosdata', database='tcs_platform'):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database
        self.conn = None
        self._connect()
    
    def _connect(self):
        """建立TDengine连接"""
        try:
            if taos is None:
                raise Exception("TDengine模块未安装")
            
            # 连接到TDengine
            self.conn = taos.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password
            )
            self._create_database()
            self._create_tables()
            print(f"TDengine数据库连接成功: {self.host}:{self.port}")
        except Exception as e:
            print(f"TDengine连接失败: {e}")
            print("提示：请确保TDengine服务已启动，或检查连接参数")
    
    def _create_database(self):
        """创建数据库"""
        try:
            self.conn.execute(f'CREATE DATABASE IF NOT EXISTS {self.database}')
            self.conn.execute(f'USE {self.database}')
            print(f"TDengine数据库 {self.database} 已就绪")
        except Exception as e:
            print(f"创建TDengine数据库失败: {e}")
    
    def _create_tables(self):
        """创建时序表"""
        try:
            # 创建超级表（Super Table）
            self.conn.execute('''
            CREATE STABLE IF NOT EXISTS temperature_data (
                ts TIMESTAMP,
                current_temp DOUBLE,
                target_temp DOUBLE,
                current_power DOUBLE,
                control_mode BINARY(20)
            ) TAGS (
                sim_id BINARY(50),
                recipe_id INT,
                device_id INT
            )
            ''')
            print("TDengine超级表 temperature_data 已创建")
        except Exception as e:
            print(f"创建TDengine表失败: {e}")
    
    def insert_temp_data(self, sim_id, sim_data):
        """插入温度数据到TDengine"""
        try:
            # 提取recipe_id
            recipe_id = int(sim_id.split('_')[-1]) if '_' in sim_id else 1
            device_id = 3  # 根据项目需求设置device_id
            
            # 创建子表名称（将特殊字符替换为下划线）
            safe_sim_id = sim_id.replace('-', '_').replace('.', '_')
            sub_table = f"temp_{safe_sim_id}"
            
            # 检查子表是否存在，不存在则创建
            try:
                self.conn.execute(f'''
                CREATE TABLE IF NOT EXISTS {sub_table} USING temperature_data 
                TAGS ('{sim_id}', {recipe_id}, {device_id})
                ''')
            except:
                pass  # 表可能已存在
            
            # 插入数据（时间戳转换为毫秒）
            timestamp_ms = int(sim_data['timestamp'] * 1000)
            self.conn.execute(f'''
            INSERT INTO {sub_table} (ts, current_temp, target_temp, current_power, control_mode)
            VALUES ({timestamp_ms}, {sim_data['current_temp']}, {sim_data['target_temp']}, 
                    {sim_data['current_power']}, '{sim_data['control_mode']}')
            ''')
        except Exception as e:
            print(f"TDengine存储失败: {e}")
    
    def get_temp_history(self, sim_id, start_time=None, end_time=None, limit=1000):
        """获取温度历史数据"""
        try:
            safe_sim_id = sim_id.replace('-', '_').replace('.', '_')
            sub_table = f"temp_{safe_sim_id}"
            
            # 构建查询条件
            where_clause = ""
            params = []
            
            if start_time:
                start_ms = int(start_time * 1000)
                where_clause += f" AND ts >= {start_ms}"
            
            if end_time:
                end_ms = int(end_time * 1000)
                where_clause += f" AND ts <= {end_ms}"
            
            query = f'''
            SELECT ts, current_temp, target_temp, current_power, control_mode
            FROM {sub_table}
            WHERE 1=1 {where_clause}
            ORDER BY ts DESC
            LIMIT {limit}
            '''
            
            result = self.conn.execute(query)
            history = []
            
            for row in result.fetchall():
                history.append({
                    "timestamp": row[0] / 1000,  # 转换为秒
                    "current_temp": row[1],
                    "target_temp": row[2],
                    "current_power": row[3],
                    "control_mode": row[4].decode('utf-8') if isinstance(row[4], bytes) else row[4]
                })
            
            return history
        except Exception as e:
            print(f"获取温度历史失败: {e}")
            return []
    
    def get_latest_temp(self, sim_id):
        """获取最新温度数据"""
        try:
            safe_sim_id = sim_id.replace('-', '_').replace('.', '_')
            sub_table = f"temp_{safe_sim_id}"
            
            result = self.conn.execute(f'''
            SELECT ts, current_temp, target_temp, current_power, control_mode
            FROM {sub_table}
            ORDER BY ts DESC
            LIMIT 1
            ''')
            
            row = result.fetchone()
            if row:
                return {
                    "timestamp": row[0] / 1000,
                    "current_temp": row[1],
                    "target_temp": row[2],
                    "current_power": row[3],
                    "control_mode": row[4].decode('utf-8') if isinstance(row[4], bytes) else row[4]
                }
            return None
        except Exception as e:
            print(f"获取最新温度失败: {e}")
            return None
    
    def delete_sim_data(self, sim_id):
        """删除指定仿真的所有数据"""
        try:
            safe_sim_id = sim_id.replace('-', '_').replace('.', '_')
            sub_table = f"temp_{safe_sim_id}"
            
            self.conn.execute(f'DROP TABLE IF EXISTS {sub_table}')
            print(f"已删除仿真 {sim_id} 的数据")
            return {"code": 0, "msg": "数据删除成功"}
        except Exception as e:
            print(f"删除仿真数据失败: {e}")
            return {"code": 1, "msg": f"删除数据失败: {e}"}
    
    def get_all_sims(self):
        """获取所有仿真任务的最新状态"""
        try:
            # 查询所有子表
            result = self.conn.execute('''
            SELECT DISTINCT sim_id FROM temperature_data
            ''')
            
            sims = []
            for row in result.fetchall():
                sim_id = row[0].decode('utf-8') if isinstance(row[0], bytes) else row[0]
                latest_data = self.get_latest_temp(sim_id)
                if latest_data:
                    sims.append({
                        "sim_id": sim_id,
                        "latest_temp": latest_data["current_temp"],
                        "latest_time": latest_data["timestamp"]
                    })
            
            return sims
        except Exception as e:
            print(f"获取仿真列表失败: {e}")
            return []
    
    def close(self):
        """关闭数据库连接"""
        if self.conn:
            self.conn.close()
            print("TDengine数据库连接已关闭")


# 定义模拟TDengine连接类
class MockTDengineConnection:
    def __init__(self):
        self.temp_data = []
    
    def insert_temp_data(self, sim_id, sim_data):
        """模拟插入温度数据"""
        self.temp_data.append({
            "sim_id": sim_id,
            "data": sim_data,
            "timestamp": time.time()
        })
    
    def get_temp_history(self, sim_id, start_time=None, end_time=None, limit=1000):
        """模拟获取历史数据"""
        return [item for item in self.temp_data if item["sim_id"] == sim_id]
    
    def get_latest_temp(self, sim_id):
        """模拟获取最新温度"""
        sim_data = [item for item in self.temp_data if item["sim_id"] == sim_id]
        if sim_data:
            return sim_data[-1]["data"]
        return None
    
    def delete_sim_data(self, sim_id):
        """模拟删除仿真数据"""
        self.temp_data = [item for item in self.temp_data if item["sim_id"] != sim_id]
        return {"code": 0, "msg": "数据删除成功"}
    
    def get_all_sims(self):
        """模拟获取所有仿真任务"""
        # 获取唯一的sim_id列表
        unique_sims = {item["sim_id"] for item in self.temp_data}
        sims = []
        for sim_id in unique_sims:
            latest_data = self.get_latest_temp(sim_id)
            if latest_data:
                sims.append({
                    "sim_id": sim_id,
                    "latest_temp": latest_data.get("current_temp", 0),
                    "latest_time": time.time()
                })
        return sims
    
    def close(self):
        pass

# 创建全局实例
# 如果TDengine未安装或连接失败，会使用模拟数据库
if taos is None:
    print("TDengine模块未安装，使用模拟数据库")
    tdengine_conn = MockTDengineConnection()
    print("已切换到模拟TDengine模式")
else:
    try:
        tdengine_conn = TDengineConnection()
        print("TDengine连接成功，将使用时序数据库存储温度数据")
    except Exception as e:
        print(f"TDengine连接失败，将使用模拟数据库: {e}")
        tdengine_conn = MockTDengineConnection()
        print("已切换到模拟TDengine模式")