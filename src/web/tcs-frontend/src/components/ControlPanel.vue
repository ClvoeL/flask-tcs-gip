<template>
  <div class="control-panel">
    <div class="panel-header">
      <h2>仿真控制面板</h2>
      <div class="status-badge" :class="statusClass">
        {{ statusText }}
      </div>
    </div>

    <div class="control-content">
      <div class="current-state">
        <div class="state-item">
          <span class="label">当前温度</span>
          <span class="value temperature">{{ currentTemp.toFixed(1) }}°C</span>
        </div>
        <div class="state-item">
          <span class="label">目标温度</span>
          <span class="value target">{{ targetTemp.toFixed(1) }}°C</span>
        </div>
        <div class="state-item">
          <span class="label">当前功率</span>
          <span class="value power">{{ currentPower.toFixed(1) }}</span>
        </div>
        <div class="state-item">
          <span class="label">运行时间</span>
          <span class="value">{{ runTime }}</span>
        </div>
      </div>

      <div class="control-section">
        <h3>控制模式</h3>
        <div class="mode-switch">
          <button
            :class="['mode-btn', { active: controlMode === 'AUTO' }]"
            @click="setMode('AUTO')"
            :disabled="!isRunning"
          >
            自动 (AUTO)
          </button>
          <button
            :class="['mode-btn', { active: controlMode === 'MANUAL' }]"
            @click="setMode('MANUAL')"
            :disabled="!isRunning"
          >
            手动 (MANUAL)
          </button>
        </div>
      </div>

      <div v-if="controlMode === 'MANUAL'" class="control-section manual-control">
        <h3>手动功率调节</h3>
        <div class="slider-container">
          <input
            type="range"
            v-model.number="manualPower"
            min="0"
            max="1000"
            step="10"
            @input="updateManualPower"
            :disabled="!isRunning || controlMode !== 'MANUAL'"
          />
          <div class="slider-labels">
            <span>0%</span>
            <span class="slider-value">{{ (manualPower / 10).toFixed(0) }}%</span>
            <span>100%</span>
          </div>
        </div>
        <div class="power-display">
          当前功率: {{ manualPower.toFixed(0) }} / 1000
        </div>
      </div>

      <div class="control-section action-buttons">
        <button
          @click="startSimulation"
          class="btn btn-start"
          :disabled="isRunning"
        >
          启动仿真
        </button>
        <button
          @click="stopSimulation"
          class="btn btn-stop"
          :disabled="!isRunning"
        >
          停止仿真
        </button>
      </div>

      <div v-if="selectedRecipe" class="recipe-info">
        <h3>当前配方信息</h3>
        <div class="recipe-details">
          <p><strong>名称:</strong> {{ selectedRecipe.name }}</p>
          <p><strong>目标温度:</strong> {{ selectedRecipe.target_temp }}°C</p>
          <p><strong>PID参数:</strong> Kp={{ selectedRecipe.kp }}, Ki={{ selectedRecipe.ki }}, Kd={{ selectedRecipe.kd }}</p>
          <p><strong>环境温度:</strong> {{ selectedRecipe.env_temp }}°C</p>
          <p><strong>散热系数:</strong> {{ selectedRecipe.env_loss }}</p>
        </div>
      </div>

      <div v-else class="recipe-info no-recipe">
        <p>请从配方管理中选择一个配方来启动仿真</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onUnmounted } from 'vue'
import { io } from 'socket.io-client'

const props = defineProps({
  selectedRecipe: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['simulation-started', 'simulation-stopped'])

const API_BASE = 'http://localhost:5000/api/control/'
const SOCKET_URL = 'http://localhost:5000'

const isRunning = ref(false)
const currentTemp = ref(25.0)
const targetTemp = ref(50.0)
const currentPower = ref(0)
const controlMode = ref('AUTO')
const manualPower = ref(0)
const runStartTime = ref(null)
const runTime = ref('00:00')

let socket = null
let timerInterval = null

const statusClass = computed(() => {
  if (isRunning.value) return 'running'
  return 'idle'
})

const statusText = computed(() => {
  if (isRunning.value) return '运行中'
  return '已停止'
})

function initSocket() {
  socket = io(SOCKET_URL)

  socket.on('connect', () => {
    console.log('WebSocket已连接')
  })

  socket.on('temp_update', (data) => {
    currentTemp.value = data.temp
    targetTemp.value = data.target_temp
  })

  socket.on('simulation_finished', (data) => {
    console.log('仿真完成:', data)
    isRunning.value = false
    stopTimer()
    emit('simulation-stopped', data)
    alert(`仿真完成！最终温度: ${data.final_temp}°C`)
  })

  socket.on('simulation_error', (data) => {
    console.error('仿真错误:', data)
    isRunning.value = false
    stopTimer()
    alert('仿真出错: ' + data.error)
  })
}

function startTimer() {
  runStartTime.value = Date.now()
  timerInterval = setInterval(() => {
    if (runStartTime.value) {
      const elapsed = Math.floor((Date.now() - runStartTime.value) / 1000)
      const minutes = Math.floor(elapsed / 60).toString().padStart(2, '0')
      const seconds = (elapsed % 60).toString().padStart(2, '0')
      runTime.value = `${minutes}:${seconds}`
    }
  }, 1000)
}

function stopTimer() {
  if (timerInterval) {
    clearInterval(timerInterval)
    timerInterval = null
  }
  runStartTime.value = null
  runTime.value = '00:00'
}

async function startSimulation() {
  if (!props.selectedRecipe) {
    alert('请先选择一个配方')
    return
  }

  try {
    const res = await fetch(`${API_BASE}start`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ recipe_id: props.selectedRecipe.id })
    })

    if (!res.ok) throw new Error(await res.text())

    const data = await res.json()
    isRunning.value = true
    controlMode.value = 'AUTO'
    manualPower.value = 0
    startTimer()
    emit('simulation-started', data)
  } catch (err) {
    console.error('启动仿真失败:', err)
    alert('启动失败: ' + err.message)
  }
}

async function stopSimulation() {
  try {
    const res = await fetch(`${API_BASE}stop`, { method: 'POST' })
    if (!res.ok) throw new Error(await res.text())

    isRunning.value = false
    stopTimer()
    emit('simulation-stopped')
  } catch (err) {
    console.error('停止仿真失败:', err)
    alert('停止失败: ' + err.message)
  }
}

async function setMode(mode) {
  if (!isRunning.value) return

  try {
    controlMode.value = mode
    if (mode === 'MANUAL') {
      const res = await fetch(`${API_BASE}mode`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ mode: 'MANUAL', power: manualPower.value })
      })
      if (!res.ok) throw new Error(await res.text())
    } else {
      const res = await fetch(`${API_BASE}mode`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ mode: 'AUTO' })
      })
      if (!res.ok) throw new Error(await res.text())
    }
  } catch (err) {
    console.error('切换模式失败:', err)
  }
}

async function updateManualPower() {
  if (!isRunning.value || controlMode.value !== 'MANUAL') return

  try {
    await fetch(`${API_BASE}mode`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ mode: 'MANUAL', power: manualPower.value })
    })
  } catch (err) {
    console.error('更新功率失败:', err)
  }
}

watch(() => props.selectedRecipe, (newRecipe) => {
  if (newRecipe) {
    targetTemp.value = newRecipe.target_temp
  }
})

onUnmounted(() => {
  if (socket) socket.disconnect()
  stopTimer()
})

initSocket()
</script>

<style scoped>
.control-panel {
  background: var(--color-background-soft);
  border-radius: 8px;
  padding: 20px;
}

.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.panel-header h2 {
  margin: 0;
  color: var(--color-heading);
}

.status-badge {
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: 500;
}

.status-badge.running {
  background: #4CAF50;
  color: white;
  animation: pulse 2s infinite;
}

.status-badge.idle {
  background: #9E9E9E;
  color: white;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.current-state {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: 15px;
  margin-bottom: 25px;
  padding: 15px;
  background: var(--color-background-mute);
  border-radius: 8px;
}

.state-item {
  text-align: center;
}

.state-item .label {
  display: block;
  font-size: 12px;
  color: var(--color-text-light-2);
  margin-bottom: 5px;
}

.state-item .value {
  font-size: 24px;
  font-weight: 600;
}

.state-item .value.temperature {
  color: #f44336;
}

.state-item .value.target {
  color: #2196F3;
}

.state-item .value.power {
  color: #FF9800;
}

.control-section {
  margin-bottom: 20px;
}

.control-section h3 {
  font-size: 14px;
  color: var(--color-text-light-2);
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.mode-switch {
  display: flex;
  gap: 10px;
}

.mode-btn {
  flex: 1;
  padding: 12px 20px;
  border: 2px solid var(--color-border);
  background: var(--color-background);
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
}

.mode-btn:hover:not(:disabled) {
  border-color: #4CAF50;
}

.mode-btn.active {
  background: #4CAF50;
  border-color: #4CAF50;
  color: white;
}

.mode-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.manual-control {
  padding: 15px;
  background: var(--color-background-mute);
  border-radius: 8px;
}

.slider-container {
  margin: 15px 0;
}

input[type="range"] {
  width: 100%;
  height: 8px;
  border-radius: 4px;
  background: #ddd;
  outline: none;
  -webkit-appearance: none;
}

input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #FF9800;
  cursor: pointer;
}

.slider-labels {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  color: var(--color-text-light-2);
  margin-top: 5px;
}

.slider-value {
  font-size: 18px;
  font-weight: 600;
  color: #FF9800;
}

.power-display {
  text-align: center;
  font-size: 14px;
  color: var(--color-text);
}

.action-buttons {
  display: flex;
  gap: 15px;
}

.btn {
  flex: 1;
  padding: 15px 20px;
  border: none;
  border-radius: 6px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
}

.btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

.btn-start {
  background: #4CAF50;
  color: white;
}

.btn-stop {
  background: #f44336;
  color: white;
}

.recipe-info {
  margin-top: 20px;
  padding: 15px;
  background: var(--color-background-mute);
  border-radius: 8px;
}

.recipe-info h3 {
  font-size: 14px;
  margin-bottom: 10px;
  color: var(--color-heading);
}

.recipe-details p {
  margin: 5px 0;
  font-size: 14px;
}

.recipe-info.no-recipe {
  text-align: center;
  color: var(--color-text-light-2);
  font-style: italic;
}
</style>
