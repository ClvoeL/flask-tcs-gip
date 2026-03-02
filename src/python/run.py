from app import app, socketio

# 测试路由
@app.route("/test", methods=["GET"])
def test():
    return {"code": 200, "msg": "后端服务启动成功！"}

if __name__ == "__main__":
    # 初始化数据库表
    with app.app_context():
        from app import db_instance
        db_instance.create_all()
        print("数据库表初始化完成")
    
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)