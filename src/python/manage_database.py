"""
数据库初始化和用户管理脚本
用于初始化数据库、添加用户、管理用户
"""
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.db.sqlite_conn import sqlite_conn
from app.db.tdengine_conn import tdengine_conn


def init_database():
    """初始化数据库"""
    print("="*60)
    print("数据库初始化")
    print("="*60)
    
    try:
        # SQLite数据库会自动初始化表
        print("✅ SQLite数据库初始化完成")
        print(f"   数据库路径: {sqlite_conn.db_path}")
        
        # TDengine数据库会自动初始化
        print("✅ TDengine数据库初始化完成")
        
        print("\n数据库表结构:")
        print("  - users (用户表)")
        print("  - recipes (配方表)")
        print("  - run_logs (运行日志表)")
        print("  - system_config (系统配置表)")
        print("  - temperature_data (时序温度数据)")
        
        print("\n默认账户:")
        print("  用户名: admin")
        print("  密码: admin123")
        print("  角色: admin")
        
        return True
    except Exception as e:
        print(f"❌ 数据库初始化失败: {e}")
        return False


def add_user(username, password, role='user'):
    """添加用户"""
    print(f"\n添加用户: {username}")
    
    try:
        result = sqlite_conn.add_user(username, password, role)
        if result["code"] == 0:
            print(f"✅ {result['msg']}")
            print(f"   用户名: {username}")
            print(f"   角色: {role}")
            return True
        else:
            print(f"❌ {result['msg']}")
            return False
    except Exception as e:
        print(f"❌ 添加用户失败: {e}")
        return False


def list_users():
    """列出所有用户"""
    print("\n" + "="*60)
    print("用户列表")
    print("="*60)
    
    try:
        users = sqlite_conn.get_all_users()
        if users:
            print(f"{'ID':<5} {'用户名':<15} {'角色':<10} {'创建时间':<20}")
            print("-"*60)
            for user in users:
                print(f"{user['id']:<5} {user['username']:<15} {user['role']:<10} {user['created_at']:<20}")
            print(f"\n总用户数: {len(users)}")
        else:
            print("暂无用户")
    except Exception as e:
        print(f"❌ 获取用户列表失败: {e}")


def test_database_connection():
    """测试数据库连接"""
    print("\n" + "="*60)
    print("数据库连接测试")
    print("="*60)
    
    # 测试SQLite连接
    try:
        users = sqlite_conn.get_all_users()
        print(f"✅ SQLite连接正常 (用户数: {len(users)})")
    except Exception as e:
        print(f"❌ SQLite连接失败: {e}")
    
    # 测试TDengine连接
    try:
        sims = tdengine_conn.get_all_sims()
        print(f"✅ TDengine连接正常 (仿真任务数: {len(sims)})")
    except Exception as e:
        print(f"❌ TDengine连接失败: {e}")


def add_default_users():
    """添加一些默认用户"""
    print("\n" + "="*60)
    print("添加默认用户")
    print("="*60)
    
    default_users = [
        {"username": "admin", "password": "admin123", "role": "admin"},
        {"username": "user1", "password": "user123", "role": "user"},
        {"username": "user2", "password": "user123", "role": "user"},
        {"username": "guest", "password": "guest123", "role": "user"}
    ]
    
    success_count = 0
    for user_info in default_users:
        if add_user(user_info["username"], user_info["password"], user_info["role"]):
            success_count += 1
    
    print(f"\n成功添加 {success_count}/{len(default_users)} 个用户")


def show_menu():
    """显示主菜单"""
    print("\n" + "="*60)
    print("数据库管理工具")
    print("="*60)
    print("1. 初始化数据库")
    print("2. 添加用户")
    print("3. 列出所有用户")
    print("4. 添加默认用户")
    print("5. 测试数据库连接")
    print("6. 退出")
    print("="*60)


def main():
    """主函数"""
    print("\n温控平台数据库管理工具")
    print("版本: 1.0.0")
    
    while True:
        show_menu()
        choice = input("\n请选择操作 (1-6): ").strip()
        
        if choice == "1":
            init_database()
        elif choice == "2":
            username = input("请输入用户名: ").strip()
            password = input("请输入密码: ").strip()
            role = input("请输入角色 (admin/user, 默认user): ").strip() or "user"
            add_user(username, password, role)
        elif choice == "3":
            list_users()
        elif choice == "4":
            add_default_users()
        elif choice == "5":
            test_database_connection()
        elif choice == "6":
            print("\n退出程序")
            break
        else:
            print("❌ 无效的选择，请重新输入")
        
        input("\n按回车键继续...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
    except Exception as e:
        print(f"\n\n程序发生错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # 关闭数据库连接
        try:
            sqlite_conn.close()
            tdengine_conn.close()
        except:
            pass