from flask import Blueprint, request, jsonify
from app import db, socketio
from app.models.models import Recipe, RunLog

recipe_bp = Blueprint('recipe', __name__, url_prefix='/api/recipe')


@recipe_bp.get('/')
def get_all_recipes():
    recipes = Recipe.query.all()
    return jsonify([r.to_dict() for r in recipes])


@recipe_bp.post('/create')
def add_recipe():
    data = request.json
    if not all(k in data for k in ['name', 'target_temp', 'duration', 'heating_rate']):
        return jsonify({"error": "缺少必要参数"}), 400

    if Recipe.query.filter_by(name=data['name']).first():
        return jsonify({"error": "配方名称已存在"}), 400

    new_recipe = Recipe(
        name=data['name'],
        target_temp=data['target_temp'],
        duration=data['duration'],
        heating_rate=data['heating_rate'],
        kp=data.get('kp', 20.0),
        ki=data.get('ki', 0.5),
        kd=data.get('kd', 0.0),
        env_temp=data.get('env_temp', 25.0),
        env_loss=data.get('env_loss', 0.02),
        heater_eff=data.get('heater_eff', 0.5),
        thermal_cap=data.get('thermal_cap', 10.0)
    )
    db.session.add(new_recipe)
    db.session.commit()
    return jsonify(new_recipe.to_dict()), 201


@recipe_bp.get('/<int:recipe_id>')
def get_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    return jsonify(recipe.to_dict())


@recipe_bp.put('/update/<int:recipe_id>')
def update_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    data = request.json

    if 'name' in data and data['name'] != recipe.name:
        if Recipe.query.filter_by(name=data['name']).first():
            return jsonify({"error": "配方名称已存在"}), 400
        recipe.name = data['name']

    if 'target_temp' in data:
        recipe.target_temp = data['target_temp']
    if 'duration' in data:
        recipe.duration = data['duration']
    if 'heating_rate' in data:
        recipe.heating_rate = data['heating_rate']
    if 'kp' in data:
        recipe.kp = data['kp']
    if 'ki' in data:
        recipe.ki = data['ki']
    if 'kd' in data:
        recipe.kd = data['kd']
    if 'env_temp' in data:
        recipe.env_temp = data['env_temp']
    if 'env_loss' in data:
        recipe.env_loss = data['env_loss']
    if 'heater_eff' in data:
        recipe.heater_eff = data['heater_eff']
    if 'thermal_cap' in data:
        recipe.thermal_cap = data['thermal_cap']

    db.session.commit()
    return jsonify(recipe.to_dict())


@recipe_bp.delete('/delete/<int:recipe_id>')
def delete_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    db.session.delete(recipe)
    db.session.commit()
    return jsonify({"msg": "配方删除成功"})