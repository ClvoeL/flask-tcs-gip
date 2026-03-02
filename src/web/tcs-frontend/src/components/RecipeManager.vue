<template>
  <div class="recipe-manager">
    <div class="header">
      <h2>配方管理</h2>
      <div>
        <button @click="showForm = true" class="btn btn-primary">新建配方</button>
        <button @click="$emit('close')" class="btn btn-secondary" style="margin-left: 10px;">关闭</button>
      </div>
    </div>

    <div class="recipe-list">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>名称</th>
            <th>目标温度 (°C)</th>
            <th>持续时间 (s)</th>
            <th>Kp</th>
            <th>Ki</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="recipe in recipes" :key="recipe.id">
            <td>{{ recipe.id }}</td>
            <td>{{ recipe.name }}</td>
            <td>{{ recipe.target_temp }}</td>
            <td>{{ recipe.duration }}</td>
            <td>{{ recipe.kp }}</td>
            <td>{{ recipe.ki }}</td>
            <td class="actions">
              <button @click="selectRecipe(recipe)" class="btn btn-sm">选择</button>
              <button @click="editRecipe(recipe)" class="btn btn-sm btn-secondary">编辑</button>
              <button @click="deleteRecipe(recipe.id)" class="btn btn-sm btn-danger">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="showForm" class="modal">
      <div class="modal-content">
        <div class="modal-header">
          <h3>{{ isEditing ? '编辑配方' : '新建配方' }}</h3>
          <span @click="closeForm" class="close">&times;</span>
        </div>
        <form @submit.prevent="submitForm">
          <div class="form-group">
            <label>配方名称</label>
            <input v-model="form.name" type="text" required />
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>目标温度 (°C)</label>
              <input v-model.number="form.target_temp" type="number" step="0.1" required />
            </div>
            <div class="form-group">
              <label>持续时间 (秒)</label>
              <input v-model.number="form.duration" type="number" required />
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>比例系数 (Kp)</label>
              <input v-model.number="form.kp" type="number" step="0.1" />
            </div>
            <div class="form-group">
              <label>积分系数 (Ki)</label>
              <input v-model.number="form.ki" type="number" step="0.01" />
            </div>
            <div class="form-group">
              <label>微分系数 (Kd)</label>
              <input v-model.number="form.kd" type="number" step="0.01" />
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>环境温度 (°C)</label>
              <input v-model.number="form.env_temp" type="number" step="0.1" />
            </div>
            <div class="form-group">
              <label>散热系数</label>
              <input v-model.number="form.env_loss" type="number" step="0.001" />
            </div>
            <div class="form-group">
              <label>加热效率</label>
              <input v-model.number="form.heater_eff" type="number" step="0.01" />
            </div>
            <div class="form-group">
              <label>热容</label>
              <input v-model.number="form.thermal_cap" type="number" step="0.1" />
            </div>
          </div>
          <div class="form-actions">
            <button type="button" @click="closeForm" class="btn btn-secondary">取消</button>
            <button type="submit" class="btn btn-primary">{{ isEditing ? '保存' : '创建' }}</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'

const emit = defineEmits(['select-recipe', 'close'])

const recipes = ref([])
const showForm = ref(false)
const isEditing = ref(false)
const editingId = ref(null)

const form = reactive({
  name: '',
  target_temp: 50,
  duration: 60,
  heating_rate: 1.0,
  kp: 20.0,
  ki: 0.5,
  kd: 0.0,
  env_temp: 25.0,
  env_loss: 0.02,
  heater_eff: 0.5,
  thermal_cap: 10.0
})

const API_BASE = 'http://127.0.0.1:5000/api/recipe'

async function fetchRecipes() {
  try {
    const res = await fetch(`${API_BASE}/`)
    recipes.value = await res.json()
  } catch (err) {
    console.error('获取配方失败:', err)
  }
}

async function submitForm() {
  try {
    const url = isEditing.value ? `${API_BASE}/update/${editingId.value}` : `${API_BASE}/create`
    const method = isEditing.value ? 'PUT' : 'POST'

    const res = await fetch(url, {
      method,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form)
    })

    if (!res.ok) throw new Error(await res.text())

    await fetchRecipes()
    closeForm()
  } catch (err) {
    console.error('保存配方失败:', err)
    alert('保存失败: ' + err.message)
  }
}

async function deleteRecipe(id) {
  if (!confirm('确定要删除这个配方吗？')) return

  try {
    const res = await fetch(`${API_BASE}/delete/${id}`, { method: 'DELETE' })
    if (!res.ok) throw new Error(await res.text())
    await fetchRecipes()
  } catch (err) {
    console.error('删除配方失败:', err)
    alert('删除失败: ' + err.message)
  }
}

function editRecipe(recipe) {
  Object.assign(form, recipe)
  editingId.value = recipe.id
  isEditing.value = true
  showForm.value = true
}

function selectRecipe(recipe) {
  emit('select-recipe', recipe)
}

function closeForm() {
  showForm.value = false
  isEditing.value = false
  editingId.value = null
  Object.assign(form, {
    name: '',
    target_temp: 50,
    duration: 60,
    heating_rate: 1.0,
    kp: 20.0,
    ki: 0.5,
    kd: 0.0,
    env_temp: 25.0,
    env_loss: 0.02,
    heater_eff: 0.5,
    thermal_cap: 10.0
  })
}

onMounted(fetchRecipes)
</script>

<style scoped>
.recipe-manager {
  background: #f8f9fa;
  border-radius: 8px;
  padding: 20px;
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  z-index: 1000;
  width: 90%;
  max-width: 900px;
  height: 80vh;
  overflow-y: auto;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  background-color: white;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.header h2 {
  margin: 0;
  color: #333;
}

.recipe-list {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  padding: 10px;
  text-align: left;
  border-bottom: 1px solid #ddd;
  color: #333;
}

th {
  background: #f0f0f0;
  font-weight: 600;
  color: #333;
}

.actions {
  display: flex;
  gap: 5px;
}

.btn {
  padding: 8px 16px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  transition: opacity 0.2s;
}

.btn:hover {
  opacity: 0.8;
}

.btn-sm {
  padding: 4px 8px;
  font-size: 12px;
}

.btn-primary {
  background: #4CAF50;
  color: white;
}

.btn-secondary {
  background: #9E9E9E;
  color: white;
}

.btn-danger {
  background: #f44336;
  color: white;
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 8px;
  padding: 20px;
  width: 90%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.modal-header h3 {
  margin: 0;
  color: #000;
  font-size: 18px;
}

.close {
  font-size: 28px;
  cursor: pointer;
  color: #000;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: 500;
  color: #000;
}

.form-group input {
  width: 100%;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
  color: #000;
}

.form-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: 15px;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}
</style>
