from flask import Blueprint, request, jsonify
from app import db, socketio
from app.models.models import Recipe, RunLog

recipe_bp = Blueprint('recipe', __name__, url_prefix='/api/recipes')


# 获取所有配方
@recipe_bp.get('/')
def get_all_recipes():
    recipes = Recipe.query.all()
    return jsonify([r.to_dict() for r in recipes])


# 添加新配方
@recipe_bp.post('/')
def add_recipe():
    data = request.json  # 前端传来的JSON数据
    # 简单校验必填字段
    if not all(k in data for k in ['name', 'target_temp', 'duration', 'heating_rate']):
        return jsonify({"error": "缺少必要参数"}), 400

    # 检查配方名称是否已存在
    if Recipe.query.filter_by(name=data['name']).first():
        return jsonify({"error": "配方名称已存在"}), 400

    new_recipe = Recipe(
        name=data['name'],
        target_temp=data['target_temp'],
        duration=data['duration'],
        heating_rate=data['heating_rate']
    )
    db.session.add(new_recipe)
    db.session.commit()
    return jsonify(new_recipe.to_dict()), 201  # 201表示创建成功