from app import db, app

with app.app_context():
    db.create_all()
    print("✅ 数据库表创建成功！")
    print("已创建的表：")
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    tables = inspector.get_table_names()
    for table in tables:
        print(f"   - {table}")
