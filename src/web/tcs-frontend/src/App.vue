<template>
  <div class="app-container">
    <header class="app-header">
      <h1>温控箱仿真平台</h1>
      <p class="subtitle">基于 Flask + Vue3 的温度控制系统仿真平台</p>
    </header>

    <main class="app-main">
      <div class="component-container">
        <RecipeManager @select-recipe="handleSelectRecipe" />
        <ControlPanel
          :selected-recipe="selectedRecipe"
          ref="controlPanel"
          @simulation-started="handleSimulationStarted"
          @simulation-stopped="handleSimulationStopped"
        />
        <TemperatureChart
          :is-running="isRunning"
          :control-mode="controlMode"
        />
      </div>
    </main>

    <footer class="app-footer">
      <p>毕业设计 - 基于 Flask 的温控箱图形化交互平台设计</p>
      <p>学生: 陈多慧 | 学号: 3122001431 | 指导老师: 徐荣华</p>
    </footer>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import RecipeManager from './components/RecipeManager.vue'
import ControlPanel from './components/ControlPanel.vue'
import TemperatureChart from './components/TemperatureChart.vue'

const selectedRecipe = ref(null)
const isRunning = ref(false)
const controlMode = ref('AUTO')
const controlPanel = ref(null)

function handleSelectRecipe(recipe) {
  selectedRecipe.value = recipe
  console.log('选择的配方:', recipe)
}

function handleSimulationStarted(data) {
  isRunning.value = true
  console.log('仿真启动:', data)
}

function handleSimulationStopped(data) {
  isRunning.value = false
  console.log('仿真停止:', data)
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

#app {
  max-width: 100%;
  margin: 0;
  padding: 0;
}

.app-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-header {
  background: rgba(0, 0, 0, 0.3);
  color: white;
  padding: 20px 30px;
  text-align: center;
  backdrop-filter: blur(10px);
}

.app-header h1 {
  font-size: 28px;
  font-weight: 600;
  margin-bottom: 5px;
}

.app-header .subtitle {
  font-size: 14px;
  opacity: 0.8;
}

.app-main {
  flex: 1;
  padding: 20px;
  max-width: 1600px;
  margin: 0 auto;
  width: 100%;
}

.component-container {
  display: flex;
  gap: 20px;
  height: 100%;
}

.component-container > * {
  flex: 1;
  min-width: 300px;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 10px;
  padding: 20px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  overflow: auto;
}

.app-footer {
  background: rgba(0, 0, 0, 0.3);
  color: white;
  padding: 15px;
  text-align: center;
  font-size: 12px;
  backdrop-filter: blur(10px);
}

.app-footer p {
  margin: 3px 0;
  opacity: 0.8;
}

@media (max-width: 1024px) {
  .component-container {
    flex-direction: column;
  }

  .component-container > * {
    min-width: auto;
  }
}

@media (max-width: 600px) {
  .app-header h1 {
    font-size: 22px;
  }

  .app-main {
    padding: 10px;
  }

  .component-container {
    gap: 15px;
  }

  .component-container > * {
    padding: 15px;
  }
}
</style>