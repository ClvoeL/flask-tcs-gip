import os

# 模拟config.py的逻辑
config_file = "D:\\a_Python_project\\grad-2026-3122001431-chenduohui-flask-tcs-gip\\src\\python\\config.py"
BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(config_file)))
DB_PATH = os.path.join(BASE_DIR, 'tcs_platform.db')

print('BASE_DIR:', BASE_DIR)
print('DB_PATH:', DB_PATH)
print('Database exists:', os.path.exists(DB_PATH))

# 检查数据库内容
import sqlite3
if os.path.exists(DB_PATH):
    conn = sqlite3.connect(DB_PATH)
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