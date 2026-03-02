import sqlite3

# 连接到数据库
db_path = r"D:\a_Python_project\grad-2026-3122001431-chenduohui-flask-tcs-gip\src\python\tcs_platform.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 查看recipes表的结构
print("Recipes table structure:")
cursor.execute("PRAGMA table_info(recipes)")
columns = cursor.fetchall()
for column in columns:
    print(f"Column: {column[1]}, Type: {column[2]}, Not Null: {column[3]}")

# 查看表中的数据
print("\nRecipes data:")
try:
    cursor.execute("SELECT * FROM recipes")
    rows = cursor.fetchall()
    print(f"Total rows: {len(rows)}")
    for row in rows:
        print(row)
except Exception as e:
    print(f"Error reading data: {e}")

conn.close()