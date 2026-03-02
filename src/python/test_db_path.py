import os

# 测试修改后的数据库路径
config_file = "D:\\a_Python_project\\grad-2026-3122001431-chenduohui-flask-tcs-gip\\src\\python\\config.py"
BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(config_file)))
print('OLD BASE_DIR:', BASE_DIR)

# 新的计算方式
BASE_DIR_NEW = os.path.abspath(os.path.dirname(config_file))
print('NEW BASE_DIR:', BASE_DIR_NEW)

DB_PATH_NEW = os.path.join(BASE_DIR_NEW, 'tcs_platform.db')
print('NEW DB_PATH:', DB_PATH_NEW)
print('Database exists:', os.path.exists(DB_PATH_NEW))

# 检查数据库内容
import sqlite3
if os.path.exists(DB_PATH_NEW):
    conn = sqlite3.connect(DB_PATH_NEW)
    cursor = conn.cursor()
    
    # 查看所有表
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print('Tables:', tables)
    
    # 查看recipes表的内容
    if ('recipes',) in tables:
        cursor.execute("SELECT * FROM recipes")
        recipes = cursor.fetchall()
        print('Recipes count:', len(recipes))
        for recipe in recipes:
            print('Recipe:', recipe)
    
    conn.close()
else:
    print('Database file does not exist')