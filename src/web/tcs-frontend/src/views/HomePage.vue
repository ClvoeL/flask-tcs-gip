<template>
  <!-- 主页面容器 -->
  <div class="home-page">
    <!-- 顶部导航栏 - 包含Logo、导航菜单和用户信息 -->
    <header class="navbar">
      <div class="navbar-left">
        <div class="logo">
          <div class="logo-icon">
            <span class="logo-bg">TC</span>
          </div>
          <span class="logo-text">温控箱仿真平台</span>
        </div>
        <nav class="nav-menu">
          <a href="#" class="nav-item active">首页</a>
          <a href="#" class="nav-item">配方管理</a>
          <a href="#" class="nav-item">历史记录</a>
          <a href="#" class="nav-item">系统设置</a>
        </nav>
      </div>
      <div class="navbar-right">
        <div class="navbar-actions">
          <button class="action-btn" title="搜索">
            <span class="action-icon">🔍</span>
          </button>
          <button class="action-btn notification" title="通知">
            <span class="action-icon">🔔</span>
            <span class="notification-badge">3</span>
          </button>
          <button class="action-btn" title="帮助">
            <span class="action-icon">❓</span>
          </button>
        </div>
        <div class="user-info">
          <div class="user-avatar">
            <span class="avatar-text">管</span>
          </div>
          <span class="user-name">管理员</span>
        </div>
        <div class="system-status">
          <span class="status-indicator online"></span>
          <span class="status-text">系统在线</span>
        </div>
      </div>
    </header>

    <!-- 主内容区域 -->
    <main class="main-content">
      <!-- 页面标题和面包屑 -->
      <div class="page-header">
        <h1>温控箱监控面板</h1>
        <div class="breadcrumb">
          <a href="#">首页</a> > <span>监控面板</span>
        </div>
      </div>

      <!-- 概览卡片 -->
      <div class="overview-section">
        <div class="overview-card">
          <div class="card-header">
            <div class="card-icon total">
              <i class="icon">📦</i>
            </div>
            <div class="card-title">
              <h3>设备总数</h3>
              <div class="card-trend positive">
                <span class="trend-icon">↑</span>
                <span class="trend-value">5%</span>
              </div>
            </div>
          </div>
          <div class="card-content">
            <div class="card-value">100</div>
            <div class="card-description">共95个温控箱</div>
            <div class="card-progress">
              <div class="progress-bar">
                <div class="progress-fill" style="width: 100%"></div>
              </div>
              <div class="progress-text">100/100</div>
            </div>
          </div>
        </div>

        <div class="overview-card">
          <div class="card-header">
            <div class="card-icon running">
              <i class="icon">🟢</i>
            </div>
            <div class="card-title">
              <h3>运行中</h3>
              <div class="card-trend positive">
                <span class="trend-icon">↑</span>
                <span class="trend-value">2</span>
              </div>
            </div>
          </div>
          <div class="card-content">
            <div class="card-value running">5</div>
            <div class="card-description">5个设备正在运行</div>
            <div class="card-progress">
              <div class="progress-bar">
                <div class="progress-fill running" style="width: 5%"></div>
              </div>
              <div class="progress-text">5%</div>
            </div>
          </div>
        </div>

        <div class="overview-card">
          <div class="card-header">
            <div class="card-icon idle">
              <i class="icon">🟡</i>
            </div>
            <div class="card-title">
              <h3>空闲</h3>
              <div class="card-trend negative">
                <span class="trend-icon">↓</span>
                <span class="trend-value">3</span>
              </div>
            </div>
          </div>
          <div class="card-content">
            <div class="card-value idle">85</div>
            <div class="card-description">85个设备处于空闲</div>
            <div class="card-progress">
              <div class="progress-bar">
                <div class="progress-fill idle" style="width: 85%"></div>
              </div>
              <div class="progress-text">85%</div>
            </div>
          </div>
        </div>

        <div class="overview-card">
          <div class="card-header">
            <div class="card-icon error">
              <i class="icon">🔴</i>
            </div>
            <div class="card-title">
              <h3>异常</h3>
              <div class="card-trend neutral">
                <span class="trend-icon">-</span>
                <span class="trend-value">0</span>
              </div>
            </div>
          </div>
          <div class="card-content">
            <div class="card-value error">0</div>
            <div class="card-description">0个设备出现异常</div>
            <div class="card-progress">
              <div class="progress-bar">
                <div class="progress-fill error" style="width: 0%"></div>
              </div>
              <div class="progress-text">0%</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 中间内容区：左侧矩阵，右侧实时数据 -->
      <div class="middle-section">
        <!-- 左侧：10x10矩阵 -->
        <div class="matrix-container">
          <div class="section-header">
            <h2>温控箱矩阵</h2>
            <div class="section-actions">
              <div class="filter-controls">
                <select class="filter-select">
                  <option value="all">全部设备</option>
                  <option value="running">运行中</option>
                  <option value="idle">空闲</option>
                  <option value="completed">已完成</option>
                  <option value="error">异常</option>
                </select>
              </div>
              <div class="action-buttons">
                <button class="btn btn-secondary">
                  <span class="btn-icon">🔄</span>
                  刷新
                </button>
                <button class="btn btn-primary">
                  <span class="btn-icon">📋</span>
                  批量操作
                </button>
                <button class="btn btn-success">
                  <span class="btn-icon">➕</span>
                  添加设备
                </button>
              </div>
            </div>
          </div>
          
          <div class="matrix-stats">
            <div class="stat-item">
              <span class="stat-label">显示:</span>
              <span class="stat-value">100</span>
              <span class="stat-unit">个设备</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">选中:</span>
              <span class="stat-value selected">0</span>
              <span class="stat-unit">个设备</span>
            </div>
          </div>
          
          <div class="matrix-grid">
            <div
              v-for="i in 100"
              :key="i"
              class="matrix-cell"
              :class="getMatrixCellClass(i)"
              @click="handleMatrixCellClick(i)"
            >
              <div class="cell-content">
                <div class="cell-selection">
                  <input type="checkbox" class="cell-checkbox">
                </div>
                <div class="cell-status-indicator"></div>
                <div class="cell-info">
                  <div class="cell-number">{{ i }}</div>
                  <div class="cell-status-text">{{ getMatrixCellStatus(i) }}</div>
                </div>
                <div class="cell-temp">
                  {{ getCellTemperature(i) }}°C
                </div>
              </div>
              <div class="cell-tooltip">
                <div class="tooltip-header">
                  <span class="tooltip-title">温控箱 {{ i }}</span>
                  <span class="tooltip-status" :class="getMatrixCellClass(i)">
                    {{ getMatrixCellStatus(i) }}
                  </span>
                </div>
                <div class="tooltip-body">
                  <div class="tooltip-row">
                    <span class="tooltip-label">当前温度:</span>
                    <span class="tooltip-value">{{ getCellTemperature(i) }}°C</span>
                  </div>
                  <div class="tooltip-row">
                    <span class="tooltip-label">目标温度:</span>
                    <span class="tooltip-value">{{ getCellTargetTemperature(i) }}°C</span>
                  </div>
                  <div class="tooltip-row">
                    <span class="tooltip-label">运行时间:</span>
                    <span class="tooltip-value">{{ getCellRuntime(i) }}</span>
                  </div>
                  <div class="tooltip-row">
                    <span class="tooltip-label">配方:</span>
                    <span class="tooltip-value">{{ getCellRecipe(i) }}</span>
                  </div>
                  <div class="tooltip-actions">
                    <button class="tooltip-btn">查看详情</button>
                    <button class="tooltip-btn">控制</button>
                    <button class="tooltip-btn" @click.stop="assignRecipeToCell(i)">分配配方</button>
                  </div>
                </div>
              </div>
            </div>
          </div>
          

        </div>

        <!-- 右侧：设备列表和操作面板 -->
        <div class="right-panel">

          <!-- 快速操作面板 -->
          <div class="panel-card quick-actions">
            <div class="section-header">
              <div class="header-left">
                <h2>快速操作</h2>
                <span class="section-description">常用功能快捷访问</span>
              </div>
            </div>
            <div class="quick-actions-grid">
              <button class="quick-action-btn" @click="openRecipeForm">
                <div class="btn-icon-large">➕</div>
                <div class="btn-text">配方管理</div>
              </button>
              <button class="quick-action-btn">
                <div class="btn-icon-large">▶️</div>
                <div class="btn-text">批量启动</div>
              </button>
              <button class="quick-action-btn">
                <div class="btn-icon-large">⏸️</div>
                <div class="btn-text">批量暂停</div>
              </button>
              <button class="quick-action-btn">
                <div class="btn-icon-large">📋</div>
                <div class="btn-text">查看报告</div>
              </button>
              <button class="quick-action-btn">
                <div class="btn-icon-large">🔄</div>
                <div class="btn-text">系统刷新</div>
              </button>
              <button class="quick-action-btn">
                <div class="btn-icon-large">⚙️</div>
                <div class="btn-text">系统设置</div>
              </button>
            </div>
          </div>

          <!-- 设备状态列表 -->
          <div class="panel-card status-list-section">
            <div class="section-header">
              <div class="header-left">
                <h2>运行中设备</h2>
                <span class="section-description">显示当前正在运行的设备</span>
              </div>
              <div class="header-right">
                <span class="status-count">5 <span class="count-unit">个设备</span></span>
                <button class="view-all-btn">查看全部</button>
              </div>
            </div>
            <div class="status-list">
              <div v-for="i in 5" :key="i" class="status-item">
                <div class="status-item-left">
                  <div class="status-indicator running"></div>
                  <div class="device-info">
                    <span class="device-number">温控箱 {{ i }}</span>
                    <span class="device-desc">配方 {{ i }}</span>
                  </div>
                </div>
                <div class="status-item-center">
                  <div class="temp-info">
                    <span class="current-temp">{{ 25 + i }}°C</span>
                    <span class="temp-separator">/</span>
                    <span class="target-temp">{{ 80 }}°C</span>
                  </div>
                  <div class="temp-progress">
                    <div class="progress-bar">
                      <div class="progress-fill" :style="{ width: ((25 + i) / 80) * 100 + '%' }"></div>
                    </div>
                  </div>
                </div>
                <div class="status-item-right">
                  <button class="action-icon-btn" title="查看详情">👁️</button>
                  <button class="action-icon-btn" title="控制">🎮</button>
                </div>
              </div>
            </div>
          </div>


        </div>
      </div>

    </main>

    <!-- 配方管理组件 -->
    <RecipeManager v-if="showRecipeManager" @select-recipe="handleRecipeSelect" @close="closeRecipeForm" />
  </div>
</template>

<script setup>
// 导入Vue核心功能和路由
import { useRouter } from 'vue-router'
import { ref, onMounted } from 'vue'
import RecipeManager from '../components/RecipeManager.vue'

// 初始化路由
const router = useRouter()

// 配方管理状态
const showRecipeManager = ref(false)
const targetCellId = ref(null) // 目标单元格ID

// 温控箱矩阵数据
let matrixData = []
try {
  const savedData = localStorage.getItem('tcs_matrix_objects')
  if (savedData) {
    matrixData = JSON.parse(savedData)
  }
} catch (error) {
  console.error('解析localStorage数据失败:', error)
  // 清除损坏的数据
  localStorage.removeItem('tcs_matrix_objects')
  matrixData = []
}
const matrixObjects = ref(matrixData)

// 打开配方表单
function openRecipeForm() {
  showRecipeManager.value = true
}

// 关闭配方表单
function closeRecipeForm() {
  showRecipeManager.value = false
}

// 处理配方选择
function handleRecipeSelect(recipe) {
  console.log('选择了配方:', recipe)
  
  // 检查是否有目标单元格ID
  if (targetCellId.value) {
    // 查找或创建对应单元格的对象
    let cellObject = matrixObjects.value.find(obj => obj.id === targetCellId.value)
    if (!cellObject) {
      // 创建新的单元格对象，保存完整的配方数据
      cellObject = {
        id: targetCellId.value,
        status: 'idle',
        recipeName: recipe.name,
        recipeData: recipe // 保存完整的配方数据
      }
      matrixObjects.value.push(cellObject)
    } else {
      // 更新现有单元格的配方
      cellObject.recipeName = recipe.name
      cellObject.recipeData = recipe // 更新完整的配方数据
    }
    
    console.log(`配方 ${recipe.name} 已分配到温控箱 ${targetCellId.value}`)
    alert(`配方 ${recipe.name} 已成功分配到温控箱 ${targetCellId.value}`)
    
    // 保存到localStorage
    localStorage.setItem('tcs_matrix_objects', JSON.stringify(matrixObjects.value))
    console.log('配方数据已保存到本地存储')
    
    // 重置目标单元格ID
    targetCellId.value = null
  }
  
  // 关闭配方管理界面
  showRecipeManager.value = false
}



// 处理矩阵对象删除
function handleMatrixObjectDelete(objectId) {
  console.log('删除了矩阵对象:', objectId)
  // 这里可以实现删除温控箱对象的逻辑
}

// 模拟数据初始化
function initMockData() {
  // 只有当没有数据时才初始化
  if (matrixObjects.value.length === 0) {
    // 生成一些模拟数据
    const mockObjects = []
    for (let i = 1; i <= 5; i++) {
      mockObjects.push({
        id: i,
        status: i % 3 === 0 ? 'running' : i % 3 === 1 ? 'idle' : 'completed',
        recipeName: `配方${i}`
      })
    }
    matrixObjects.value = mockObjects
  }
}

// 页面加载时初始化数据
onMounted(initMockData)

/**
 * 获取矩阵单元格的CSS类
 * @param {number} i - 单元格索引
 * @returns {string} 状态类名（idle/running/completed/empty）
 */
function getMatrixCellClass(i) {
  const cellObject = matrixObjects.value.find(obj => obj.id === i)
  if (!cellObject) return 'empty'
  return cellObject.status
}

/**
 * 获取矩阵单元格的状态文本
 * @param {number} i - 单元格索引
 * @returns {string} 状态中文文本
 */
function getMatrixCellStatus(i) {
  // 状态映射表
  const statusMap = {
    idle: '空闲',
    running: '运行中',
    completed: '已完成',
    empty: '空'
  }
  return statusMap[getMatrixCellClass(i)] || '未知'
}

/**
 * 获取单元格当前温度
 * @param {number} i - 单元格索引
 * @returns {number} 当前温度
 */
function getCellTemperature(i) {
  const cellObject = matrixObjects.value.find(obj => obj.id === i)
  if (!cellObject) return 25
  // 模拟温度数据
  return Math.round((25 + Math.random() * 10) * 10) / 10
}

/**
 * 获取单元格目标温度
 * @param {number} i - 单元格索引
 * @returns {number} 目标温度
 */
function getCellTargetTemperature(i) {
  const cellObject = matrixObjects.value.find(obj => obj.id === i)
  if (!cellObject) return 0
  // 模拟目标温度数据
  return 80
}

/**
 * 获取单元格运行时间
 * @param {number} i - 单元格索引
 * @returns {string} 运行时间
 */
function getCellRuntime(i) {
  const cellObject = matrixObjects.value.find(obj => obj.id === i)
  if (!cellObject) return '00:00:00'
  // 模拟运行时间
  return '01:23:45'
}

/**
 * 获取单元格配方名称
 * @param {number} i - 单元格索引
 * @returns {string} 配方名称
 */
function getCellRecipe(i) {
  const cellObject = matrixObjects.value.find(obj => obj.id === i)
  if (!cellObject) return '无'
  return cellObject.recipeName || '无'
}

/**
 * 处理矩阵单元格点击事件
 * @param {number} i - 点击的单元格索引
 */
function handleMatrixCellClick(i) {
  const cellObject = matrixObjects.value.find(obj => obj.id === i)
  console.log('点击了矩阵单元格:', i, cellObject)
  
  // 跳转到仿真详情页面，传递配方数据
  router.push({
    name: 'simulation',
    params: { objectId: i },
    query: cellObject && cellObject.recipeData ? { 
      recipeId: cellObject.recipeData.id,
      recipeName: cellObject.recipeData.name,
      targetTemp: cellObject.recipeData.target_temp,
      kp: cellObject.recipeData.kp,
      ki: cellObject.recipeData.ki,
      kd: cellObject.recipeData.kd,
      t_env: cellObject.recipeData.t_env,
      k_env: cellObject.recipeData.k_env,
      k_heater: cellObject.recipeData.k_heater,
      c: cellObject.recipeData.c
    } : {}
  })
}

/**
 * 分配配方到单元格
 * @param {number} i - 单元格索引
 */
function assignRecipeToCell(i) {
  console.log('分配配方到单元格:', i)
  // 保存目标单元格ID
  targetCellId.value = i
  // 打开配方管理界面，让用户选择配方
  showRecipeManager.value = true
}
</script>

<style scoped>
/* 全局样式重置 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

/* 全局CSS变量定义 */
:root {
  /* 主题色 */
  --primary-color: #1890ff;
  --success-color: #52c41a;
  --warning-color: #faad14;
  --error-color: #ff4d4f;
  
  /* 文字颜色 */
  --text-primary: #333;
  --text-secondary: #666;
  --text-tertiary: #999;
  --text-light: #fff;
  
  /* 背景色 */
  --bg-primary: #fff;
  --bg-secondary: #fafafa;
  --bg-tertiary: #f5f5f5;
  --bg-light: #f0f2f5;
  
  /* 边框颜色 */
  --border-color: #f0f0f0;
  
  /* 阴影效果 */
  --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.08);
  --shadow-md: 0 4px 16px rgba(0, 0, 0, 0.1);
  
  /* 圆角 */
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
  --radius-xl: 12px;
}

/* 主页面容器 */
.home-page {
  height: 100vh;
  width: 100vw;
  background-color: var(--bg-light);
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}

/* 导航栏 */
.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 32px;
  height: 72px;
  background: linear-gradient(135deg, #1890ff 0%, #096dd9 100%);
  box-shadow: var(--shadow-md);
  position: sticky;
  top: 0;
  z-index: 100;
  width: 100%;
  box-sizing: border-box;
}

/* 导航栏左侧 */
.navbar-left {
  display: flex;
  align-items: center;
  gap: 48px;
}

/* Logo区域 */
.logo {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo-icon {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-bg {
  color: white;
  font-size: 18px;
  font-weight: bold;
}

.logo-text {
  font-size: 20px;
  font-weight: 600;
  color: white;
}

/* 导航菜单 */
.nav-menu {
  display: flex;
  gap: 32px;
}

.nav-item {
  color: rgba(255, 255, 255, 0.8);
  text-decoration: none;
  font-size: 15px;
  font-weight: 500;
  padding: 10px 0;
  border-bottom: 3px solid transparent;
  transition: all 0.3s ease;
}

.nav-item:hover, .nav-item.active {
  color: white;
  border-bottom-color: white;
}

/* 导航栏右侧 */
.navbar-right {
  display: flex;
  align-items: center;
  gap: 24px;
}

.navbar-actions {
  display: flex;
  gap: 16px;
  align-items: center;
}

.action-btn {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.15);
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  transition: all 0.3s ease;
  position: relative;
}

.action-btn:hover {
  background: rgba(255, 255, 255, 0.25);
  transform: translateY(-2px);
}

.notification-badge {
  position: absolute;
  top: -2px;
  right: -2px;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: #ff4d4f;
  color: white;
  font-size: 11px;
  font-weight: bold;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 14px;
  color: white;
}

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
}

.avatar-text {
  font-size: 16px;
  font-weight: bold;
  color: white;
}

.system-status {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: white;
  background: rgba(255, 255, 255, 0.1);
  padding: 8px 16px;
  border-radius: 20px;
}

.status-indicator {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background-color: #d9d9d9;
}

.status-indicator.online {
  background-color: #52c41a;
}

/* 主内容区域 */
.main-content {
  padding: 24px;
  max-width: 100%;
  margin: 0;
  width: 100%;
  box-sizing: border-box;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 24px;
  overflow-y: auto;
}

/* 页面标题 */
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 24px;
  color: #333;
  margin: 0;
}

.breadcrumb {
  font-size: 14px;
  color: #666;
}

.breadcrumb a {
  color: #1890ff;
  text-decoration: none;
}

.breadcrumb a:hover {
  text-decoration: underline;
}

/* 概览卡片 */
.overview-section {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 24px;
}

.overview-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  border-left: 4px solid #1890ff;
  height: 140px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-sizing: border-box;
}

.overview-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
}

.card-header {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 20px;
}

.card-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.card-icon.total {
  background: linear-gradient(135deg, #e6f7ff 0%, #bae7ff 100%);
}

.card-icon.running {
  background: linear-gradient(135deg, #f6ffed 0%, #d9f7be 100%);
}

.card-icon.idle {
  background: linear-gradient(135deg, #fff7e6 0%, #ffe7ba 100%);
}

.card-icon.error {
  background: linear-gradient(135deg, #fff2f0 0%, #ffccc7 100%);
}

.card-title {
  flex: 1;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h3 {
  font-size: 16px;
  color: #666;
  margin: 0;
  font-weight: 500;
}

.card-trend {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.card-trend.positive {
  background: #f6ffed;
  color: #52c41a;
}

.card-trend.negative {
  background: #fff2f0;
  color: #ff4d4f;
}

.card-trend.neutral {
  background: #f5f5f5;
  color: #999;
}

.trend-icon {
  font-size: 10px;
}

.card-content {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.card-value {
  font-size: 40px;
  font-weight: 600;
  color: #333;
  line-height: 1;
}

.card-value.running {
  color: #52c41a;
}

.card-value.idle {
  color: #faad14;
}

.card-value.error {
  color: #ff4d4f;
}

.card-description {
  font-size: 14px;
  color: #999;
  margin-bottom: 8px;
}

.card-progress {
  display: flex;
  align-items: center;
  gap: 12px;
}

.progress-bar {
  flex: 1;
  height: 6px;
  background: #f0f0f0;
  border-radius: 3px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: #1890ff;
  border-radius: 3px;
  transition: width 0.3s ease;
}

.progress-fill.running {
  background: #52c41a;
}

.progress-fill.idle {
  background: #faad14;
}

.progress-fill.error {
  background: #ff4d4f;
}

.progress-text {
  font-size: 12px;
  color: #999;
  min-width: 40px;
  text-align: right;
}

/* 中间内容区 */
.middle-section {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 40px;
  margin-bottom: 0;
  align-items: stretch;
  flex: 1;
  min-height: 0;
}

/* 矩阵容器 */
.matrix-container {
  background-color: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  height: 100%;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  min-height: 1200px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 2px solid #f5f5f5;
}

.section-header h2 {
  font-size: 20px;
  color: #333;
  margin: 0;
  font-weight: 600;
}

.section-actions {
  display: flex;
  align-items: center;
  gap: 20px;
}

/* 过滤器控件 */
.filter-controls {
  display: flex;
  align-items: center;
}

.filter-select {
  padding: 8px 16px;
  border: 1px solid #d9d9d9;
  border-radius: 6px;
  background-color: white;
  color: #666;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  min-width: 120px;
}

.filter-select:hover {
  border-color: #1890ff;
}

/* 操作按钮 */
.action-buttons {
  display: flex;
  gap: 10px;
}

/* 按钮样式 */
.btn {
  padding: 10px 20px;
  border: 1px solid #d9d9d9;
  border-radius: 6px;
  background-color: white;
  color: #666;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 500;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.btn-primary {
  border-color: #1890ff;
  background-color: #1890ff;
  color: white;
}

.btn-primary:hover {
  background-color: #40a9ff;
  border-color: #40a9ff;
}

.btn-secondary {
  border-color: #d9d9d9;
  background-color: #f5f5f5;
  color: #666;
}

.btn-secondary:hover {
  background-color: #e8e8e8;
}

.btn-success {
  border-color: #52c41a;
  background-color: #52c41a;
  color: white;
}

.btn-success:hover {
  background-color: #73d13d;
  border-color: #73d13d;
}

.btn-icon {
  font-size: 14px;
}

.btn-sm {
  padding: 6px 12px;
  font-size: 12px;
}

.btn-xs {
  padding: 4px 8px;
  font-size: 12px;
}

/* 矩阵统计信息 */
.matrix-stats {
  display: flex;
  gap: 32px;
  margin-bottom: 20px;
  padding: 16px;
  background: #fafafa;
  border-radius: 8px;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 6px;
}

.stat-label {
  font-size: 14px;
  color: #666;
  font-weight: 500;
}

.stat-value {
  font-size: 20px;
  font-weight: 600;
  color: #333;
}

.stat-value.selected {
  color: #1890ff;
}

.stat-unit {
  font-size: 14px;
  color: #999;
}

/* 矩阵网格 */
.matrix-grid {
  display: grid;
  grid-template-columns: repeat(10, 1fr);
  grid-template-rows: repeat(10, 1fr);
  gap: 4px;
  background-color: #e0ddddff;
  border-radius: 8px;
  padding: 8px;
  flex: 1;
  width: 100%;
  overflow: visible;
  margin-bottom: 24px;
  min-height: 900px;
}

.matrix-cell {
  background-color: #ffffff;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  position: relative;
  transition: all 0.2s ease;
  border: 2px solid transparent;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.matrix-cell:hover {
  transform: scale(1.05);
  z-index: 10;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.matrix-cell.idle {
  background-color: #ffffff;
  border-color: #e6f7ff;
}

.matrix-cell.running {
  background-color: #f6ffed;
  border-color: #52c41a;
}

.matrix-cell.completed {
  background-color: #fff7e6;
  border-color: #faad14;
}

.matrix-cell.error {
  background-color: #fff2f0;
  border-color: #ff4d4f;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0% {
    box-shadow: 0 0 0 0 rgba(255, 77, 79, 0.4);
  }
  70% {
    box-shadow: 0 0 0 6px rgba(255, 77, 79, 0);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(255, 77, 79, 0);
  }
}

/* 单元格内容 */
.cell-content {
  position: relative;
  width: 100%;
  height: 100%;
  padding: 4px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
}

.cell-selection {
  position: absolute;
  top: 4px;
  right: 4px;
  z-index: 5;
}

.cell-checkbox {
  width: 14px;
  height: 14px;
  cursor: pointer;
}

.cell-status-indicator {
  position: absolute;
  top: 4px;
  left: 4px;
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.matrix-cell.idle .cell-status-indicator {
  background-color: #1890ff;
}

.matrix-cell.running .cell-status-indicator {
  background-color: #52c41a;
  animation: blink 2s infinite;
}

.matrix-cell.completed .cell-status-indicator {
  background-color: #faad14;
}

.matrix-cell.error .cell-status-indicator {
  background-color: #ff4d4f;
  animation: blink 1s infinite;
}

@keyframes blink {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}

.cell-info {
  text-align: center;
  margin: 4px 0;
}

.cell-number {
  font-size: 12px;
  font-weight: bold;
  color: #333;
  margin-bottom: 2px;
}

.cell-status-text {
  font-size: 9px;
  color: #999;
  text-transform: uppercase;
  font-weight: 500;
}

.cell-temp {
  font-size: 11px;
  font-weight: bold;
  color: #1890ff;
  background: rgba(24, 144, 255, 0.1);
  padding: 2px 6px;
  border-radius: 10px;
}

/* 单元格悬停提示 */
.cell-tooltip {
  position: absolute;
  top: 100%;
  left: 50%;
  transform: translateX(-50%) translateY(10px);
  background-color: white;
  color: #333;
  padding: 12px;
  border-radius: 6px;
  font-size: 12px;
  z-index: 100;
  min-width: 200px;
  max-width: 250px;
  opacity: 0;
  visibility: hidden;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  border: 1px solid #e8e8e8;
}

.matrix-cell:hover .cell-tooltip {
  opacity: 1;
  visibility: visible;
  transform: translateX(-50%) translateY(0);
}

.tooltip-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  padding-bottom: 12px;
  border-bottom: 1px solid #f5f5f5;
}

.tooltip-title {
  font-weight: bold;
  font-size: 16px;
  color: #333;
}

.tooltip-status {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
  text-transform: uppercase;
}

.tooltip-status.idle {
  background-color: #e6f7ff;
  color: #1890ff;
}

.tooltip-status.running {
  background-color: #f6ffed;
  color: #52c41a;
}

.tooltip-status.completed {
  background-color: #fff7e6;
  color: #faad14;
}

.tooltip-status.error {
  background-color: #fff2f0;
  color: #ff4d4f;
}

.tooltip-body {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.tooltip-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.tooltip-label {
  font-size: 13px;
  color: #666;
}

.tooltip-value {
  font-size: 13px;
  font-weight: 500;
  color: #333;
}

.tooltip-actions {
  display: flex;
  gap: 8px;
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid #f5f5f5;
}

.tooltip-btn {
  flex: 1;
  padding: 6px 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  background-color: white;
  color: #666;
  font-size: 12px;
  cursor: pointer;
  transition: all 0.3s;
}

.tooltip-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}



/* 监控面板 */
.monitoring-panel {
  display: flex;
  flex-direction: column;
  gap: 24px;
  width: 100%;
  height: 100%;
  min-height: 1550px;
  box-sizing: border-box;
  background-color: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
}

.right-panel {
  display: flex;
  flex-direction: column;
  gap: 24px;
  width: 100%;
  height: 100%;
  min-height: 600px;
  box-sizing: border-box;
  background-color: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
}

/* 面板卡片 */
.panel-card {
  background-color: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  border-left: 4px solid #1890ff;
  flex: 1;
  min-height: 300px;
}

/* 快速操作面板 */
.quick-actions {
  flex: 1;
  min-height: 300px;
}

/* 设备状态列表 */
.status-list-section {
  flex: 1;
  min-height: 300px;
}

.panel-card:hover {
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.1);
}

/* 章节标题 */
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 2px solid #f5f5f5;
}

.header-left {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.section-header h2 {
  font-size: 18px;
  color: #333;
  margin: 0;
  font-weight: 600;
}

.section-description {
  font-size: 12px;
  color: #999;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

/* 图表区域 */
.chart-section {
  min-height: 300px;
}

.chart-controls {
  display: flex;
  gap: 8px;
  align-items: center;
}

.time-btn {
  padding: 6px 14px;
  border: 1px solid #d9d9d9;
  border-radius: 16px;
  background-color: white;
  color: #666;
  font-size: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.time-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}

.time-btn.active {
  background-color: #1890ff;
  color: white;
  border-color: #1890ff;
}

.chart-container {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.chart-title {
  font-size: 14px;
  font-weight: 500;
  color: #666;
}

.chart-actions {
  display: flex;
  gap: 6px;
}

.chart-action-btn {
  width: 32px;
  height: 32px;
  border: none;
  background: #f5f5f5;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.chart-action-btn:hover {
  background: #e8e8e8;
  transform: scale(1.1);
}

.chart-placeholder {
  height: 300px;
  background-color: #fafafa;
  border-radius: 8px;
  overflow: hidden;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

.placeholder-content {
  text-align: center;
  padding: 20px;
}

.placeholder-icon {
  font-size: 48px;
  margin-bottom: 12px;
  color: #1890ff;
  opacity: 0.5;
}

.placeholder-text {
  font-size: 16px;
  margin-bottom: 6px;
  color: #666;
  font-weight: 500;
}

.placeholder-subtext {
  font-size: 12px;
  color: #999;
  margin-bottom: 16px;
}

.chart-preview {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 12px;
  background: rgba(255, 255, 255, 0.8);
  border-radius: 6px;
}

.preview-line {
  height: 4px;
  background: linear-gradient(90deg, #1890ff 0%, #40a9ff 50%, #91d5ff 100%);
  border-radius: 2px;
  opacity: 0.6;
  animation: pulse 2s infinite;
}

.preview-line:nth-child(2) {
  background: linear-gradient(90deg, #52c41a 0%, #73d13d 50%, #95de64 100%);
  animation-delay: 0.3s;
}

.preview-line:nth-child(3) {
  background: linear-gradient(90deg, #faad14 0%, #ffc53d 50%, #ffe58f 100%);
  animation-delay: 0.6s;
}

.chart-legend {
  display: flex;
  justify-content: center;
  gap: 20px;
  padding: 8px;
  background: #f5f5f5;
  border-radius: 6px;
}

.chart-legend-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  color: #666;
}

.legend-line {
  width: 16px;
  height: 2px;
  border-radius: 1px;
}

.legend-line.main {
  background: #1890ff;
}

.legend-line.target {
  background: #52c41a;
}

.legend-line.avg {
  background: #faad14;
}

/* 状态列表 */
.status-list-section {
  min-height: 280px;
}

.status-count {
  font-size: 14px;
  color: #1890ff;
  font-weight: 600;
}

.count-unit {
  color: #999;
  font-weight: normal;
}

.view-all-btn {
  padding: 6px 12px;
  border: 1px solid #1890ff;
  border-radius: 16px;
  background-color: white;
  color: #1890ff;
  font-size: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.view-all-btn:hover {
  background-color: #1890ff;
  color: white;
}

.status-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-height: 240px;
  overflow-y: auto;
  padding-right: 4px;
}

.status-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px;
  background-color: #fafafa;
  border-radius: 8px;
  transition: all 0.3s ease;
  border: 1px solid transparent;
}

.status-item:hover {
  background-color: #f0f7ff;
  border-color: #91d5ff;
  transform: translateX(4px);
}

.status-item-left {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 1;
}

.status-indicator {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  flex-shrink: 0;
}

.status-indicator.running {
  background-color: #52c41a;
  animation: blink 2s infinite;
}

.device-info {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.device-number {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.device-desc {
  font-size: 11px;
  color: #999;
}

.status-item-center {
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
  margin: 0 12px;
}

.temp-info {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
}

.current-temp {
  font-weight: 600;
  color: #1890ff;
}

.temp-separator {
  color: #999;
}

.target-temp {
  color: #666;
}

.temp-progress {
  width: 100%;
}

.temp-progress .progress-bar {
  height: 4px;
  background: #e8e8e8;
  border-radius: 2px;
  overflow: hidden;
}

.temp-progress .progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #1890ff 0%, #40a9ff 100%);
  border-radius: 2px;
}

.status-item-right {
  display: flex;
  gap: 6px;
}

.action-icon-btn {
  width: 32px;
  height: 32px;
  border: none;
  background: transparent;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.action-icon-btn:hover {
  background: rgba(24, 144, 255, 0.1);
  transform: scale(1.1);
}

/* 快速操作 */
.quick-actions {
  min-height: 240px;
}

.quick-actions-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

.quick-action-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 20px 16px;
  border: 1px solid #f0f0f0;
  border-radius: 8px;
  background-color: white;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.quick-action-btn:hover {
  background-color: #f0f7ff;
  border-color: #91d5ff;
  transform: translateY(-4px);
  box-shadow: 0 4px 12px rgba(24, 144, 255, 0.15);
}

.btn-icon-large {
  font-size: 32px;
  margin-bottom: 8px;
  color: #1890ff;
}

.btn-text {
  font-size: 12px;
  color: #666;
  font-weight: 500;
  text-align: center;
}

/* 滚动条样式 */
.status-list::-webkit-scrollbar {
  width: 6px;
}

.status-list::-webkit-scrollbar-track {
  background: #f5f5f5;
  border-radius: 3px;
}

.status-list::-webkit-scrollbar-thumb {
  background: #d9d9d9;
  border-radius: 3px;
}

.status-list::-webkit-scrollbar-thumb:hover {
  background: #bfbfbf;
}

/* 底部区域 */
.bottom-section {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin-top: 32px;
}

/* 系统消息区域 */
.news-section {
  min-height: 200px;
}

.news-stats {
  display: flex;
  gap: 8px;
  align-items: center;
}

.stat-badge {
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 11px;
  font-weight: 500;
  text-transform: uppercase;
  color: white;
}

.stat-badge.info {
  background-color: #1890ff;
}

.stat-badge.success {
  background-color: #52c41a;
}

.stat-badge.warning {
  background-color: #faad14;
}

.stat-badge.error {
  background-color: #ff4d4f;
}

.news-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-height: 240px;
  overflow-y: auto;
  padding-right: 4px;
}

.news-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 16px;
  background-color: #fafafa;
  border-radius: 8px;
  transition: all 0.3s ease;
  border: 1px solid transparent;
  border-left: 4px solid #1890ff;
}

.news-item:hover {
  background-color: #f0f7ff;
  border-color: #91d5ff;
  transform: translateX(4px);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.news-item.success {
  border-left-color: #52c41a;
  background-color: #f6ffed;
}

.news-item.info {
  border-left-color: #1890ff;
  background-color: #e6f7ff;
}

.news-item.warning {
  border-left-color: #faad14;
  background-color: #fff7e6;
}

.news-item.error {
  border-left-color: #ff4d4f;
  background-color: #fff2f0;
}

.news-icon {
  width: 32px;
  height: 32px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 14px;
  color: white;
  flex-shrink: 0;
}

.news-item.success .news-icon {
  background-color: #52c41a;
}

.news-item.info .news-icon {
  background-color: #1890ff;
}

.news-item.warning .news-icon {
  background-color: #faad14;
}

.news-item.error .news-icon {
  background-color: #ff4d4f;
}

.news-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.news-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.news-title {
  font-size: 14px;
  font-weight: 600;
  color: #333;
}

.news-time {
  font-size: 12px;
  color: #999;
}

.news-desc {
  font-size: 13px;
  color: #666;
  line-height: 1.4;
}

/* 系统信息区域 */
.system-info-section {
  min-height: 200px;
}

.refresh-btn {
  width: 32px;
  height: 32px;
  border: 1px solid #1890ff;
  border-radius: 6px;
  background-color: white;
  color: #1890ff;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.refresh-btn:hover {
  background-color: #1890ff;
  color: white;
  transform: rotate(180deg);
}

.system-info-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.info-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 16px;
  background-color: #fafafa;
  border-radius: 8px;
  transition: all 0.3s ease;
  border: 1px solid #f0f0f0;
}

.info-item:hover {
  background-color: #f0f7ff;
  border-color: #91d5ff;
  transform: translateY(-2px);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.info-icon {
  width: 32px;
  height: 32px;
  border-radius: 6px;
  background-color: #e6f7ff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  flex-shrink: 0;
}

.info-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.info-label {
  font-size: 12px;
  color: #999;
  text-transform: uppercase;
  font-weight: 500;
}

.info-value {
  font-size: 18px;
  color: #333;
  font-weight: 600;
}

.info-progress {
  width: 100%;
}

.info-progress .progress-bar {
  height: 4px;
  background: #e8e8e8;
  border-radius: 2px;
  overflow: hidden;
}

.info-progress .progress-fill {
  height: 100%;
  border-radius: 2px;
  transition: width 0.3s ease;
}

.info-progress .progress-fill.cpu {
  background: linear-gradient(90deg, #52c41a 0%, #73d13d 100%);
}

.info-progress .progress-fill.memory {
  background: linear-gradient(90deg, #faad14 0%, #ffc53d 100%);
}

.info-progress .progress-fill.disk {
  background: linear-gradient(90deg, #1890ff 0%, #40a9ff 100%);
}

/* 页脚 */
.footer {
  background: linear-gradient(135deg, #1890ff 0%, #096dd9 100%);
  border-top: 1px solid rgba(255, 255, 255, 0.2);
  padding: 48px 24px 24px;
  margin-top: 64px;
  color: white;
}

.footer-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 40px;
  max-width: 1800px;
  margin: 0 auto 24px;
}

.footer-section {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.footer-section h3 {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
  color: white;
}

.footer-section p {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
  line-height: 1.6;
  margin: 0;
}

.footer-links {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.footer-links a {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
  text-decoration: none;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
}

.footer-links a:hover {
  color: white;
  transform: translateX(4px);
}

.footer-contact {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.contact-item {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
}

.contact-icon {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
}

.footer-bottom {
  max-width: 1800px;
  margin: 0 auto;
  padding-top: 24px;
  border-top: 1px solid rgba(255, 255, 255, 0.2);
  text-align: center;
  font-size: 14px;
  color: rgba(255, 255, 255, 0.6);
}

.footer-bottom p {
  margin: 0;
}

/* 响应式设计 */
/* 大屏幕设备（1400px以下） */
@media (max-width: 1400px) {
  .middle-section {
    grid-template-columns: 1fr;
  }
  
  .bottom-section {
    grid-template-columns: 1fr;
  }
  
  .monitoring-panel {
    flex-direction: column;
    gap: 24px;
  }
  
  .monitoring-chart {
    width: 100%;
  }
  
  .monitoring-list {
    width: 100%;
  }
}

/* 平板设备（1024px以下） */
@media (max-width: 1024px) {
  .navbar {
    padding: 0 24px;
  }
  
  .navbar-left {
    gap: 24px;
  }
  
  .nav-menu {
    gap: 20px;
  }
  
  .nav-item {
    font-size: 14px;
  }
  
  .navbar-right {
    gap: 16px;
  }
  
  .nav-btn {
    padding: 8px 16px;
    font-size: 14px;
  }
  
  .main-content {
    padding: 24px;
  }
  
  .matrix-container {
    height: 500px;
  }
  
  .matrix-grid {
    gap: 6px;
  }
  
  .matrix-cell {
    padding: 8px 4px;
  }
  
  .cell-id {
    font-size: 10px;
  }
  
  .cell-status {
    font-size: 18px;
  }
  
  .cell-temperature {
    font-size: 10px;
  }
}

/* 小平板设备（768px以下） */
@media (max-width: 768px) {
  .navbar {
    padding: 0 16px;
  }
  
  .navbar-left {
    gap: 16px;
  }
  
  .nav-menu {
    display: none;
  }
  
  .logo-text {
    font-size: 18px;
  }
  
  .navbar-right {
    gap: 8px;
  }
  
  .nav-btn {
    padding: 6px 12px;
    font-size: 13px;
  }
  
  .main-content {
    padding: 16px;
  }
  
  .overview-section {
    grid-template-columns: 1fr;
  }
  
  .matrix-container {
    height: 400px;
  }
  
  .matrix-grid {
    grid-template-columns: repeat(5, 1fr);
    grid-template-rows: repeat(20, 1fr);
    gap: 4px;
  }
  
  .matrix-cell {
    padding: 6px 2px;
  }
  
  .cell-id {
    font-size: 9px;
  }
  
  .cell-status {
    font-size: 16px;
  }
  
  .cell-temperature {
    font-size: 9px;
  }
  
  .monitoring-controls {
    flex-direction: column;
    gap: 16px;
  }
  
  .control-group {
    flex-direction: column;
    gap: 8px;
    align-items: flex-start;
  }
  
  .chart-header {
    flex-direction: column;
    gap: 12px;
    align-items: flex-start;
  }
  
  .info-grid {
    grid-template-columns: 1fr;
  }
  
  .footer-content {
    grid-template-columns: 1fr;
    gap: 32px;
  }
  
  .footer-section {
    gap: 12px;
  }
}

/* 手机设备（480px以下） */
@media (max-width: 480px) {
  .navbar {
    height: 60px;
    padding: 0 12px;
  }
  
  .logo-icon {
    width: 32px;
    height: 32px;
  }
  
  .logo-bg {
    font-size: 14px;
  }
  
  .logo-text {
    font-size: 16px;
  }
  
  .navbar-right {
    display: none;
  }
  
  .main-content {
    padding: 12px;
  }
  
  .overview-card {
    padding: 16px;
  }
  
  .card-value {
    font-size: 24px;
  }
  
  .card-label {
    font-size: 14px;
  }
  
  .matrix-container {
    height: 350px;
  }
  
  .matrix-grid {
    grid-template-columns: repeat(4, 1fr);
    grid-template-rows: repeat(25, 1fr);
  }
  
  .matrix-cell {
    padding: 4px 2px;
  }
  
  .cell-id {
    font-size: 8px;
  }
  
  .cell-status {
    font-size: 14px;
  }
  
  .cell-temperature {
    font-size: 8px;
  }
  
  .status-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 8px;
  }
  
  .status-info {
    width: 100%;
  }
  
  .status-progress {
    width: 100%;
  }
  
  .message-card {
    padding: 16px;
  }
  
  .message-header {
    flex-direction: column;
    gap: 8px;
    align-items: flex-start;
  }
  
  .info-item {
    padding: 16px;
  }
  
  .info-progress {
    height: 24px;
  }
  
  .footer {
    padding: 32px 16px 16px;
  }
  
  .footer-section h3 {
    font-size: 16px;
  }
  
  .footer-section p {
    font-size: 13px;
  }
  
  .footer-links a {
    font-size: 13px;
  }
  
  .contact-item {
    font-size: 13px;
    gap: 8px;
  }
}
</style>
