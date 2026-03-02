<template>
  <div class="simulation-page">
    <header class="simulation-header">
      <div class="header-content">
        <h1>仿真详情</h1>
        <button @click="goBack" class="btn btn-primary">
          返回首页
        </button>
      </div>
      <div class="object-info">
        <h2>仿真对象: {{ objectName }}</h2>
        <div class="status-badge" :class="statusClass">
          {{ statusText }}
        </div>
      </div>
    </header>

    <main class="simulation-main">
      <div class="content-section">
        <!-- 左侧：实时数据面板 -->
        <div class="data-panel">
          <h3>实时数据</h3>
          <div class="data-grid">
            <div class="data-item">
              <label>当前温度</label>
              <div class="data-value current-temp">{{ currentTemp }}°C</div>
            </div>
            <div class="data-item">
              <label>目标温度</label>
              <div class="data-value target-temp">{{ targetTemp }}°C</div>
            </div>
            <div class="data-item">
              <label>当前功率</label>
              <div class="data-value power">{{ currentPower }}%</div>
            </div>
            <div class="data-item">
              <label>控制模式</label>
              <div class="data-value mode">{{ controlMode }}</div>
            </div>
            <div class="data-item">
              <label>运行时间</label>
              <div class="data-value time">{{ runningTime }}</div>
            </div>
            <div class="data-item">
              <label>配方</label>
              <div class="data-value recipe">{{ recipeName || '无' }}</div>
            </div>
          </div>

        </div>

        <!-- 中间：PID控制参数面板 -->
        <div class="pid-panel">
          <h3>PID控制参数</h3>
          
          <div class="pid-params">
            <div class="pid-param-item">
              <label>比例系数 (Kp)</label>
              <div class="param-control">
                <input
                  type="range"
                  class="param-slider"
                  min="0"
                  max="10"
                  step="0.1"
                  v-model.number="pidParams.kp"
                >
                <span class="param-value">{{ pidParams.kp.toFixed(1) }}</span>
              </div>
            </div>
            <div class="pid-param-item">
              <label>积分系数 (Ki)</label>
              <div class="param-control">
                <input
                  type="range"
                  class="param-slider"
                  min="0"
                  max="1"
                  step="0.01"
                  v-model.number="pidParams.ki"
                >
                <span class="param-value">{{ pidParams.ki.toFixed(2) }}</span>
              </div>
            </div>
            <div class="pid-param-item">
              <label>微分系数 (Kd)</label>
              <div class="param-control">
                <input
                  type="range"
                  class="param-slider"
                  min="0"
                  max="5"
                  step="0.1"
                  v-model.number="pidParams.kd"
                >
                <span class="param-value">{{ pidParams.kd.toFixed(1) }}</span>
              </div>
            </div>
          </div>

          <!-- 控制模式切换 -->
          <div class="control-mode-section">
            <div class="mode-toggle">
              <span class="mode-label">控制模式:</span>
              <div class="toggle-switch">
                <label class="switch">
                  <input type="checkbox" v-model="isManualMode" @change="toggleControlMode">
                  <span class="slider"></span>
                </label>
                <span class="mode-indicator">{{ isManualMode ? '手动' : '自动' }}</span>
              </div>
            </div>
          </div>

          <!-- 手动功率控制 -->
          <div class="manual-control-section" v-if="isManualMode">
            <div class="manual-control-header">
              <label>手动功率控制</label>
              <span class="power-value">{{ manualPower.toFixed(1) }}%</span>
            </div>
            <input
              type="range"
              class="power-slider"
              min="0"
              max="100"
              step="0.1"
              v-model="manualPower"
              @input="handleManualPowerChange"
            >
          </div>

          <!-- 控制按钮 -->
          <div class="control-buttons">
            <button @click="startSimulation" class="btn btn-success" :disabled="isRunning">
              开始仿真
            </button>
            <button @click="stopSimulation" class="btn btn-danger" :disabled="!isRunning">
              停止仿真
            </button>
          </div>
        </div>

        <!-- 右侧：温度图表 -->
        <div class="chart-panel">
          <h3>温度曲线</h3>
          <TemperatureChart
            :is-running="isRunning"
            :control-mode="controlMode"
            :current-temp="currentTemp"
            :target-temp="targetTemp"
            ref="chartRef"
          />
        </div>
      </div>

      <!-- 底部：数据导出和保存 -->
      <div class="export-section">
        <h3>数据管理</h3>
        <div class="export-buttons">
          <button @click="saveSimulationData" class="btn btn-primary">
            保存仿真数据
          </button>
          <button @click="exportSimulationData" class="btn btn-secondary">
            导出数据 (CSV)
          </button>
        </div>
      </div>
    </main>

    <footer class="simulation-footer">
      <p>仿真数据每秒钟更新一次 | 数据点最多保存60个</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import TemperatureChart from '../components/TemperatureChart.vue'
import { io } from 'socket.io-client'

const route = useRoute()
const router = useRouter()
const chartRef = ref(null)

// 路由参数
const objectId = route.params.objectId
const recipeId = route.query.recipeId
const recipeName = route.query.recipeName || '无'
const targetTempFromQuery = route.query.targetTemp
const kpFromQuery = route.query.kp
const kiFromQuery = route.query.ki
const kdFromQuery = route.query.kd
const tEnvFromQuery = route.query.t_env
const kEnvFromQuery = route.query.k_env
const kHeaterFromQuery = route.query.k_heater
const cFromQuery = route.query.c

// 仿真对象信息
const objectName = ref(`温控箱 ${objectId}`)
const status = ref('idle') // idle, running, completed
const isRunning = computed(() => status.value === 'running')

// 实时数据
const currentTemp = ref(25.0)
const targetTemp = ref(targetTempFromQuery ? parseFloat(targetTempFromQuery) : 80.0)
const currentPower = ref(0.0)
const controlMode = ref('AUTO')
const runningTime = ref('00:00:00')

// 手动控制相关变量
const manualPower = ref(0.0)
const isManualMode = ref(controlMode.value === 'MANUAL')

// 自动控制相关变量 (PID控制器)
const pidParams = ref({
  kp: kpFromQuery ? parseFloat(kpFromQuery) : 2.0,  // 比例系数
  ki: kiFromQuery ? parseFloat(kiFromQuery) : 0.1,  // 积分系数
  kd: kdFromQuery ? parseFloat(kdFromQuery) : 0.5   // 微分系数
})
const pidIntegral = ref(0.0)
const prevError = ref(0.0)

// 监听控制模式变化
const controlModeWatcher = watch(controlMode, (newVal) => {
  isManualMode.value = newVal === 'MANUAL'
  if (isManualMode.value) {
    currentPower.value = manualPower.value
  } else {
    pidIntegral.value = 0.0
    prevError.value = 0.0
  }
})

// 定时器
let timer = null
let startTime = null

// 状态显示计算
const statusText = computed(() => {
  const statusMap = {
    idle: '未运行',
    running: '运行中',
    completed: '已完成'
  }
  return statusMap[status.value] || '未知'
})

const statusClass = computed(() => {
  const classMap = {
    idle: 'status-idle',
    running: 'status-running',
    completed: 'status-completed'
  }
  return classMap[status.value] || 'status-idle'
})

// 返回首页
function goBack() {
  console.log('点击了返回首页按钮')
  // 断开WebSocket连接
  if (socket) {
    socket.disconnect()
    socket = null
  }
  // 清除定时器
  if (timer) {
    clearInterval(timer)
    timer = null
  }
  console.log('正在导航回首页...')
  router.push('/')
}

// 开始仿真
function startSimulation() {
  status.value = 'running'
  startTime = Date.now()
  
  // 向后端发送启动仿真请求
  const params = {
    recipe_id: recipeId,
    custom_params: {
      target_temp: targetTemp.value,
      kp: pidParams.value.kp,
      ki: pidParams.value.ki,
      kd: pidParams.value.kd,
      env_temp: tEnvFromQuery ? parseFloat(tEnvFromQuery) : 25.0,
      env_loss: kEnvFromQuery ? parseFloat(kEnvFromQuery) : 0.02,
      heater_eff: kHeaterFromQuery ? parseFloat(kHeaterFromQuery) : 0.5,
      thermal_cap: cFromQuery ? parseFloat(cFromQuery) : 10.0
    }
  }
  
  fetch('http://localhost:5000/api/control/start', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(params)
  })
  .then(response => response.json())
  .then(data => {
    if (data.error) {
      console.error('启动仿真失败:', data.error)
      status.value = 'idle'
    } else {
      console.log('仿真启动成功:', data)
    }
  })
  .catch(error => {
    console.error('启动仿真出错:', error)
    status.value = 'idle'
  })
  
  // 启动定时器更新运行时间
  timer = setInterval(updateRunningTime, 1000)
}

// 更新温度和功率（仿真模型）
function updateTemperature() {
  if (!isRunning.value) return
  
  // 温度变化速率（仿真模型）
  const heatRate = 0.5  // 功率100%时每秒升温0.5°C
  const coolingRate = 0.1  // 自然冷却速率
  
  // 计算温度变化
  let tempChange = 0
  if (isManualMode.value) {
    // 手动模式：直接使用手动功率
    tempChange = (manualPower.value / 100) * heatRate - coolingRate
  } else {
    // 自动模式：使用PID控制器计算功率
    const error = targetTemp.value - currentTemp.value
    
    // PID计算
    const pTerm = pidParams.value.kp * error
    pidIntegral.value += error
    const iTerm = pidParams.value.ki * pidIntegral.value
    const dTerm = pidParams.value.kd * (error - prevError.value)
    
    // 计算功率（限制在0-100%之间）
    currentPower.value = Math.max(0, Math.min(100, pTerm + iTerm + dTerm))
    
    // 更新前一个误差
    prevError.value = error
    
    // 计算温度变化
    tempChange = (currentPower.value / 100) * heatRate - coolingRate
  }
  
  // 更新当前温度
  currentTemp.value = Math.max(0, currentTemp.value + tempChange)
}

// 停止仿真
function stopSimulation() {
  status.value = 'completed'
  if (timer) {
    clearInterval(timer)
    timer = null
  }
  
  // 向后端发送停止仿真请求
  fetch('http://localhost:5000/api/control/stop', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    }
  })
  .then(response => response.json())
  .then(data => {
    console.log('仿真停止成功:', data)
  })
  .catch(error => {
    console.error('停止仿真出错:', error)
  })
}

// 更新运行时间
function updateRunningTime() {
  if (!startTime) return
  
  const elapsed = Date.now() - startTime
  const hours = Math.floor(elapsed / (1000 * 60 * 60))
  const minutes = Math.floor((elapsed % (1000 * 60 * 60)) / (1000 * 60))
  const seconds = Math.floor((elapsed % (1000 * 60)) / 1000)
  
  runningTime.value = `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`
}

// 保存仿真数据
function saveSimulationData() {
  // 这里可以实现保存仿真数据的逻辑
  // 例如调用后端API保存数据
  alert('仿真数据已保存！')
}

// 导出仿真数据
function exportSimulationData() {
  // 这里可以实现导出CSV的逻辑
  // 例如获取图表数据并转换为CSV格式
  alert('CSV导出功能开发中！')
}

// 处理手动功率变化
function handleManualPowerChange() {
  if (isManualMode.value) {
    currentPower.value = manualPower.value
  }
}

// 切换控制模式
function toggleControlMode() {
  const newMode = isManualMode.value ? 'AUTO' : 'MANUAL'
  controlMode.value = newMode
  isManualMode.value = newMode === 'MANUAL'
  
  // 向后端发送模式切换请求
  fetch('http://localhost:5000/api/control/mode', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      mode: newMode,
      power: manualPower.value * 10 // 转换为后端需要的功率范围
    })
  })
  .then(response => response.json())
  .then(data => {
    console.log('模式切换成功:', data)
  })
  .catch(error => {
    console.error('模式切换出错:', error)
  })
}

// WebSocket连接
let socket = null

// 组件挂载时
onMounted(() => {
  // 可以从后端获取仿真对象的详细信息
  console.log('仿真对象ID:', objectId)
  console.log('配方ID:', recipeId)
  
  // 建立WebSocket连接
  console.log('正在连接WebSocket...')
  socket = io('http://localhost:5000', {
    transports: ['websocket'],
    reconnection: true,
    reconnectionAttempts: 5,
    reconnectionDelay: 1000
  })
  
  socket.on('connect', () => {
    console.log('WebSocket已连接，socket ID:', socket.id)
  })
  
  socket.on('connect_error', (error) => {
    console.error('WebSocket连接错误:', error)
  })
  
  socket.on('disconnect', (reason) => {
    console.log('WebSocket已断开连接:', reason)
  })
  
  socket.on('temp_update', (data) => {
    console.log('收到温度更新:', data)
    // 确保data是对象
    if (typeof data === 'object' && data !== null) {
      // 强制更新前端数据，确保响应式系统能检测到变化
      currentTemp.value = parseFloat(data.temp)
      targetTemp.value = parseFloat(data.target_temp)
      currentPower.value = parseFloat(data.current_power)
      controlMode.value = data.control_mode
      isManualMode.value = data.control_mode === 'MANUAL'
      
      console.log('更新后的数据:', {
        currentTemp: currentTemp.value,
        targetTemp: targetTemp.value,
        currentPower: currentPower.value,
        controlMode: controlMode.value,
        isManualMode: isManualMode.value
      })
    } else {
      console.error('收到无效的温度更新数据:', data)
    }
  })
  
  socket.on('simulation_finished', (data) => {
    console.log('仿真结束:', data)
    status.value = 'completed'
  })
  
  socket.on('disconnect', () => {
    console.log('WebSocket已断开连接')
  })
})

// 组件卸载时
onUnmounted(() => {
  if (timer) {
    clearInterval(timer)
  }
  // 停止监听控制模式变化
  controlModeWatcher()
  
  // 断开WebSocket连接
  if (socket) {
    socket.disconnect()
    socket = null
  }
})
</script>

<style scoped>
.simulation-page {
  height: 100vh;
  width: 100vw;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  overflow: hidden;
}

/* 确保body和html也充满整个页面 */
:deep(html),
:deep(body) {
  height: 100%;
  width: 100%;
  margin: 0;
  padding: 0;
  overflow: hidden;
}

.simulation-header {
  background: rgba(0, 0, 0, 0.3);
  color: white;
  padding: 20px 30px;
  backdrop-filter: blur(10px);
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.header-content h1 {
  margin: 0;
  font-size: 28px;
}

.object-info {
  display: flex;
  align-items: center;
  gap: 20px;
}

.object-info h2 {
  margin: 0;
  font-size: 20px;
}

.status-badge {
  padding: 6px 15px;
  border-radius: 20px;
  font-weight: bold;
  font-size: 14px;
}

.status-idle {
  background-color: #ffc107;
  color: #333;
}

.status-running {
  background-color: #28a745;
  color: white;
}

.status-completed {
  background-color: #6c757d;
  color: white;
}

.simulation-main {
  flex: 1;
  padding: 20px;
  max-width: 100%;
  margin: 0;
  width: 100%;
  overflow-y: auto;
  box-sizing: border-box;
}

.content-section {
  display: grid;
  grid-template-columns: 250px 300px 2.2fr;
  gap: 20px;
  margin-bottom: 20px;
  height: calc(100% - 100px);
  min-height: 0;
  width: 100%;
  max-width: 1800px;
  margin: 0 auto 20px;
}

.data-panel,
.chart-panel,
.pid-panel {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 10px;
  padding: 20px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  height: 100%;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  overflow: hidden;
}

.chart-panel > :last-child {
  flex: 1;
  min-height: 0;
  overflow: hidden;
}

.data-panel h3,
.chart-panel h3,
.pid-panel h3,
.export-section h3 {
  margin-top: 0;
  margin-bottom: 20px;
  color: #000;
  border-bottom: 2px solid #667eea;
  padding-bottom: 10px;
}

.data-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 15px;
  margin-bottom: 20px;
}

.data-item {
  display: flex;
  flex-direction: column;
}

.data-item label {
  font-size: 14px;
  color: #666;
  margin-bottom: 5px;
}

.data-value {
  font-size: 24px;
  font-weight: bold;
  color: #333;
}

.current-temp {
  color: #e74c3c;
}

.target-temp {
  color: #3498db;
}

.power {
  color: #f39c12;
}

.mode {
  color: #27ae60;
}

.time {
  color: #9b59b6;
}

.recipe {
  color: #16a085;
}

.control-buttons {
  display: flex;
  gap: 10px;
  justify-content: center;
}

.export-section {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 10px;
  padding: 20px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  margin-top: auto;
}

.export-buttons {
  display: flex;
  gap: 10px;
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary {
  background-color: #3498db;
  color: white;
}

.btn-primary:hover {
  background-color: #2980b9;
}

.btn-secondary {
  background-color: #95a5a6;
  color: white;
}

.btn-secondary:hover {
  background-color: #7f8c8d;
}

.btn-success {
  background-color: #2ecc71;
  color: white;
}

.btn-success:hover {
  background-color: #27ae60;
}

.btn-danger {
  background-color: #e74c3c;
  color: white;
}

.btn-danger:hover {
  background-color: #c0392b;
}

.btn:disabled {
  background-color: #bdc3c7;
  cursor: not-allowed;
}

/* 控制模式切换 */
.control-mode-section {
  margin-bottom: 20px;
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
  border: 1px solid #e9ecef;
}

.mode-toggle {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.mode-label {
  font-size: 14px;
  color: #666;
  font-weight: 500;
}

.toggle-switch {
  display: flex;
  align-items: center;
  gap: 10px;
}

.switch {
  position: relative;
  display: inline-block;
  width: 50px;
  height: 24px;
}

.switch input {
  opacity: 0;
  width: 0;
  height: 0;
}

.slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: #ccc;
  transition: .4s;
  border-radius: 24px;
}

.slider:before {
  position: absolute;
  content: "";
  height: 18px;
  width: 18px;
  left: 3px;
  bottom: 3px;
  background-color: white;
  transition: .4s;
  border-radius: 50%;
}

input:checked + .slider {
  background-color: #667eea;
}

input:focus + .slider {
  box-shadow: 0 0 1px #667eea;
}

input:checked + .slider:before {
  transform: translateX(26px);
}

.mode-indicator {
  font-size: 14px;
  font-weight: 600;
  color: #000 !important;
}

/* 手动功率控制 */
.manual-control-section {
  margin-bottom: 20px;
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
  border: 1px solid #e9ecef;
}

.manual-control-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.manual-control-header label {
  font-size: 14px;
  color: #666;
  font-weight: 500;
}

.power-value {
  font-size: 18px;
  font-weight: bold;
  color: #667eea;
}

.power-slider {
  width: 100%;
  height: 8px;
  border-radius: 5px;
  background: #ddd;
  outline: none;
  opacity: 0.7;
  transition: opacity .2s;
}

.power-slider:hover {
  opacity: 1;
}

.power-slider::-webkit-slider-thumb {
  appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #667eea;
  cursor: pointer;
}

.power-slider::-moz-range-thumb {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #667eea;
  cursor: pointer;
  border: none;
}

/* 自动控制参数 */
.auto-control-section {
  margin-bottom: 20px;
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
  border: 1px solid #e9ecef;
}

.auto-control-section h4 {
  margin-top: 0;
  margin-bottom: 15px;
  font-size: 16px;
  color: #333;
  font-weight: 600;
}

.pid-params {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.pid-param-item {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.pid-param-item label {
  font-size: 14px;
  color: #000 !important;
  font-weight: 500;
}

.mode-label {
  font-size: 14px;
  color: #000 !important;
  font-weight: 500;
}

.manual-control-header label {
  font-size: 14px;
  color: #000 !important;
  font-weight: 500;
}

.param-control {
  display: flex;
  align-items: center;
  gap: 10px;
}

.param-slider {
  flex: 1;
  height: 8px;
  border-radius: 5px;
  background: #ddd;
  outline: none;
  opacity: 0.7;
  transition: opacity .2s;
}

.param-slider:hover {
  opacity: 1;
}

.param-slider::-webkit-slider-thumb {
  appearance: none;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: #667eea;
  cursor: pointer;
}

.param-slider::-moz-range-thumb {
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: #667eea;
  cursor: pointer;
  border: none;
}

.param-value {
  min-width: 50px;
  font-size: 14px;
  font-weight: 600;
  color: #667eea;
  text-align: right;
}

.simulation-footer {
  background: rgba(0, 0, 0, 0.3);
  color: white;
  padding: 15px;
  text-align: center;
  font-size: 12px;
  backdrop-filter: blur(10px);
  margin-top: auto;
}

@media (max-width: 1024px) {
  .content-section {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 600px) {
  .header-content {
    flex-direction: column;
    gap: 10px;
  }

  .object-info {
    flex-direction: column;
    gap: 10px;
    align-items: flex-start;
  }

  .control-buttons,
  .export-buttons {
    flex-direction: column;
  }
}
</style>
