import os

# 测试路径生成
def test_path():
    # 模拟 sqlite_conn.py 中的路径生成逻辑
    db_dir = os.path.join(os.path.dirname(__file__), 'app', 'db', '..', '..')
    db_path = os.path.join(db_dir, 'tcs_platform.db')
    print(f"路径1: {db_path}")
    
    # 测试 os.path.abspath
    abs_path = os.path.abspath(db_path)
    print(f"路径2 (绝对路径): {abs_path}")
    
    # 直接从 __file__ 计算
    current_file = os.path.abspath(__file__)
    print(f"当前文件: {current_file}")
    
    # 计算到 src/python 目录
    python_dir = os.path.dirname(current_file)
    print(f"Python目录: {python_dir}")
    
    # 直接在 Python 目录创建数据库路径
    direct_path = os.path.join(python_dir, 'tcs_platform.db')
    print(f"直接路径: {direct_path}")

if __name__ == "__main__":
    test_path()
