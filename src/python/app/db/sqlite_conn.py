"""
SQLite数据库连接模块
包含用户表、配方表、运行日志表
"""
import sqlite3
import os
import hashlib


class SQLiteConnection:
    def __init__(self):
        self.db_path = self._get_db_path()
        self.conn = None
        self.cursor = None
        self._connect()
    
    def _get_db_path(self):
        """获取数据库路径"""
        # 直接计算到src/python目录的绝对路径
        current_file = os.path.abspath(__file__)
        # 从sqlite_conn.py向上三级到src/python目录
        python_dir = os.path.dirname(os.path.dirname(os.path.dirname(current_file)))
        # 在python目录创建数据库文件
        db_path = os.path.join(python_dir, 'tcs_platform.db')
        # 确保目录存在
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        return db_path
    
    def _connect(self):
        """建立数据库连接"""
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.cursor = self.conn.cursor()
            self._create_tables()
            self._init_default_user()
            print(f"SQLite数据库连接成功: {self.db_path}")
        except Exception as e:
            print(f"SQLite连接失败: {e}")
    
    def _create_tables(self):
        """创建必要的表"""
        # 用户表
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # 配方表
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            target_temp REAL NOT NULL,
            kp REAL NOT NULL,
            ki REAL NOT NULL,
            kd REAL NOT NULL,
            t_env REAL DEFAULT 25.0,
            k_env REAL DEFAULT 0.02,
            k_heater REAL DEFAULT 0.5,
            c REAL DEFAULT 10.0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # 运行日志表
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS run_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            recipe_id INTEGER,
            current_temp REAL NOT NULL,
            target_temp REAL NOT NULL,
            current_power REAL NOT NULL,
            control_mode TEXT NOT NULL,
            status TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (recipe_id) REFERENCES recipes (id)
        )
        ''')
        
        # 系统配置表
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS system_config (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            config_key TEXT UNIQUE NOT NULL,
            config_value TEXT NOT NULL,
            description TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        self.conn.commit()
    
    def _init_default_user(self):
        """初始化默认用户"""
        try:
            # 检查是否已有用户
            self.cursor.execute('SELECT COUNT(*) FROM users')
            user_count = self.cursor.fetchone()[0]
            
            if user_count == 0:
                # 创建默认管理员账户
                default_password = self._hash_password('admin123')
                self.cursor.execute('''
                INSERT INTO users (username, password, role)
                VALUES (?, ?, ?)
                ''', ('admin', default_password, 'admin'))
                self.conn.commit()
                print("默认用户已创建: admin / admin123")
        except Exception as e:
            print(f"初始化默认用户失败: {e}")
    
    def _hash_password(self, password):
        """密码哈希（简单MD5，生产环境建议使用更安全的算法）"""
        return hashlib.md5(password.encode()).hexdigest()
    
    def verify_user(self, username, password):
        """验证用户登录"""
        try:
            hashed_password = self._hash_password(password)
            self.cursor.execute('''
            SELECT id, username, role FROM users
            WHERE username = ? AND password = ?
            ''', (username, hashed_password))
            user = self.cursor.fetchone()
            return user
        except Exception as e:
            print(f"用户验证失败: {e}")
            return None
    
    def add_user(self, username, password, role='user'):
        """添加用户"""
        try:
            hashed_password = self._hash_password(password)
            self.cursor.execute('''
            INSERT INTO users (username, password, role)
            VALUES (?, ?, ?)
            ''', (username, hashed_password, role))
            self.conn.commit()
            return {"code": 0, "msg": "用户添加成功"}
        except sqlite3.IntegrityError:
            return {"code": 1, "msg": "用户名已存在"}
        except Exception as e:
            print(f"添加用户失败: {e}")
            return {"code": 1, "msg": f"添加用户失败: {e}"}
    
    def get_all_users(self):
        """获取所有用户"""
        try:
            self.cursor.execute('SELECT id, username, role, created_at FROM users')
            users = []
            for row in self.cursor.fetchall():
                users.append({
                    "id": row[0],
                    "username": row[1],
                    "role": row[2],
                    "created_at": row[3]
                })
            return users
        except Exception as e:
            print(f"获取用户列表失败: {e}")
            return []
    
    def log_sim_data(self, sim_id, sim_data):
        """记录仿真数据到SQLite"""
        try:
            recipe_id = int(sim_id.split('_')[-1]) if '_' in sim_id else 1
            self.cursor.execute('''
            INSERT INTO run_logs (recipe_id, current_temp, target_temp, current_power, control_mode, status)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                recipe_id,
                sim_data['current_temp'],
                sim_data['target_temp'],
                sim_data['current_power'],
                sim_data['control_mode'],
                'running'
            ))
            self.conn.commit()
        except Exception as e:
            print(f"SQLite存储失败: {e}")
    
    def save_recipe(self, recipe_data):
        """保存配方"""
        try:
            self.cursor.execute('''
            INSERT INTO recipes (name, target_temp, kp, ki, kd, t_env, k_env, k_heater, c)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                recipe_data['name'],
                recipe_data['target_temp'],
                recipe_data['kp'],
                recipe_data['ki'],
                recipe_data['kd'],
                recipe_data.get('t_env', 25.0),
                recipe_data.get('k_env', 0.02),
                recipe_data.get('k_heater', 0.5),
                recipe_data.get('c', 10.0)
            ))
            self.conn.commit()
            return {"code": 0, "msg": "配方保存成功", "recipe_id": self.cursor.lastrowid}
        except Exception as e:
            print(f"保存配方失败: {e}")
            return {"code": 1, "msg": f"保存配方失败: {e}"}
    
    def get_recipes(self):
        """获取所有配方"""
        try:
            self.cursor.execute('SELECT * FROM recipes ORDER BY created_at DESC')
            recipes = []
            for row in self.cursor.fetchall():
                recipes.append({
                    "id": row[0],
                    "name": row[1],
                    "target_temp": row[2],
                    "kp": row[3],
                    "ki": row[4],
                    "kd": row[5],
                    "t_env": row[6],
                    "k_env": row[7],
                    "k_heater": row[8],
                    "c": row[9],
                    "created_at": row[10]
                })
            return recipes
        except Exception as e:
            print(f"获取配方列表失败: {e}")
            return []
    
    def get_recipe_by_id(self, recipe_id):
        """根据ID获取配方"""
        try:
            self.cursor.execute('SELECT * FROM recipes WHERE id = ?', (recipe_id,))
            row = self.cursor.fetchone()
            if row:
                return {
                    "id": row[0],
                    "name": row[1],
                    "target_temp": row[2],
                    "kp": row[3],
                    "ki": row[4],
                    "kd": row[5],
                    "t_env": row[6],
                    "k_env": row[7],
                    "k_heater": row[8],
                    "c": row[9],
                    "created_at": row[10]
                }
            return None
        except Exception as e:
            print(f"获取配方失败: {e}")
            return None
    
    def get_run_logs(self, recipe_id=None, limit=100):
        """获取运行日志"""
        try:
            if recipe_id:
                self.cursor.execute('''
                SELECT * FROM run_logs 
                WHERE recipe_id = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
                ''', (recipe_id, limit))
            else:
                self.cursor.execute('''
                SELECT * FROM run_logs 
                ORDER BY timestamp DESC 
                LIMIT ?
                ''', (limit,))
            
            logs = []
            for row in self.cursor.fetchall():
                logs.append({
                    "id": row[0],
                    "recipe_id": row[1],
                    "current_temp": row[2],
                    "target_temp": row[3],
                    "current_power": row[4],
                    "control_mode": row[5],
                    "status": row[6],
                    "timestamp": row[7]
                })
            return logs
        except Exception as e:
            print(f"获取运行日志失败: {e}")
            return []
    
    def close(self):
        """关闭数据库连接"""
        if self.conn:
            self.conn.close()
            print("SQLite数据库连接已关闭")


# 创建全局实例
sqlite_conn = SQLiteConnection()
