"""
用户管理API路由
提供用户登录、注册、管理等功能
"""
from flask import Blueprint, request, jsonify
from app.db.sqlite_conn import sqlite_conn

user_bp = Blueprint('user', __name__, url_prefix='/api/user')


@user_bp.post('/login')
def login():
    """用户登录"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({
                "code": 1,
                "msg": "用户名和密码不能为空"
            }), 400
        
        # 验证用户
        user = sqlite_conn.verify_user(username, password)
        
        if user:
            return jsonify({
                "code": 0,
                "msg": "登录成功",
                "user": {
                    "id": user[0],
                    "username": user[1],
                    "role": user[2]
                }
            }), 200
        else:
            return jsonify({
                "code": 1,
                "msg": "用户名或密码错误"
            }), 401
            
    except Exception as e:
        return jsonify({
            "code": 1,
            "msg": f"登录失败: {e}"
        }), 500


@user_bp.post('/register')
def register():
    """用户注册"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        role = data.get('role', 'user')
        
        if not username or not password:
            return jsonify({
                "code": 1,
                "msg": "用户名和密码不能为空"
            }), 400
        
        # 添加用户
        result = sqlite_conn.add_user(username, password, role)
        
        if result["code"] == 0:
            return jsonify(result), 201
        else:
            return jsonify(result), 400
            
    except Exception as e:
        return jsonify({
            "code": 1,
            "msg": f"注册失败: {e}"
        }), 500


@user_bp.get('/list')
def list_users():
    """获取用户列表（需要管理员权限）"""
    try:
        users = sqlite_conn.get_all_users()
        return jsonify({
            "code": 0,
            "msg": "获取用户列表成功",
            "users": users,
            "count": len(users)
        }), 200
    except Exception as e:
        return jsonify({
            "code": 1,
            "msg": f"获取用户列表失败: {e}"
        }), 500


@user_bp.get('/current')
def get_current_user():
    """获取当前登录用户信息"""
    # 这里应该从session或token中获取当前用户信息
    # 暂时返回模拟数据
    return jsonify({
        "code": 0,
        "msg": "获取当前用户成功",
        "user": {
            "id": 1,
            "username": "admin",
            "role": "admin"
        }
    }), 200