<template>
  <div class="api-test-demo">
    <h2>前后端联调测试</h2>
    
    <div class="test-section">
      <h3>配方管理测试</h3>
      <button @click="getRecipes">获取配方列表</button>
      <button @click="addTestRecipe">添加测试配方</button>
      <div v-if="recipes.length > 0" class="recipes-list">
        <h4>配方列表:</h4>
        <div v-for="recipe in recipes" :key="recipe.id" class="recipe-item">
          <strong>{{ recipe.name }}</strong> - 目标温度: {{ recipe.target_temp }}°C, 
          持续时间: {{ recipe.duration }}s, 加热速率: {{ recipe.heating_rate }}
        </div>
      </div>
    </div>
    
    <div class="test-section">
      <h3>温控模拟测试</h3>
      <button @click="startSimulation" :disabled="isRunning">启动模拟</button>
      <button @click="stopSimulation" :disabled="!isRunning">停止模拟</button>
      <button @click="getStatus">获取状态</button>
      <div class="status-info">
        <p>运行状态: {{ isRunning ? '运行中' : '已停止' }}</p>
        <p>当前温度: {{ currentTemp }}°C</p>
        <p>目标温度: {{ targetTemp }}°C</p>
      </div>
    </div>
    
    <div class="test-section">
      <h3>测试结果</h3>
      <pre class="result">{{ result }}</pre>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'APITestDemo',
  data() {
    return {
      recipes: [],
      isRunning: false,
      currentTemp: 25.0,
      targetTemp: 50.0,
      result: '点击按钮进行API测试...'
    }
  },
  methods: {
    async getRecipes() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/recipe/');
        this.recipes = response.data;
        this.result = `获取到 ${this.recipes.length} 个配方`;
      } catch (error) {
        console.error('获取配方失败:', error);
        this.result = `获取配方失败: ${error.message}`;
      }
    },
    
    async addTestRecipe() {
      try {
        const testRecipe = {
          name: '测试配方_' + new Date().getTime(),
          target_temp: 80,
          duration: 60,
          heating_rate: 2.0
        };
        
        const response = await axios.post('http://127.0.0.1:5000/api/recipe/', testRecipe);
        this.result = `添加配方成功: ${response.data.name}`;
        // 重新获取配方列表
        this.getRecipes();
      } catch (error) {
        console.error('添加配方失败:', error);
        this.result = `添加配方失败: ${error.message}`;
      }
    },
    
    async startSimulation() {
      try {
        const response = await axios.post('http://127.0.0.1:5000/api/control/start', {
          custom_params: {
            target_temp: 80
          }
        });
        this.isRunning = true;
        this.result = `模拟启动成功: ${response.data.msg}`;
        // 定期获取状态
        this.pollStatus();
      } catch (error) {
        console.error('启动模拟失败:', error);
        this.result = `启动模拟失败: ${error.message}`;
      }
    },
    
    async stopSimulation() {
      try {
        const response = await axios.post('http://127.0.0.1:5000/api/control/stop');
        this.isRunning = false;
        this.result = `模拟停止成功: ${response.data.msg}`;
      } catch (error) {
        console.error('停止模拟失败:', error);
        this.result = `停止模拟失败: ${error.message}`;
      }
    },
    
    async getStatus() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/api/control/status');
        const data = response.data;
        this.isRunning = data.is_running;
        this.currentTemp = data.current_temp;
        this.targetTemp = data.target_temp;
        this.result = `获取状态成功 - 运行中: ${data.is_running}, 当前温度: ${data.current_temp}°C`;
      } catch (error) {
        console.error('获取状态失败:', error);
        this.result = `获取状态失败: ${error.message}`;
      }
    },
    
    pollStatus() {
      if (!this.isRunning) return;
      
      this.getStatus();
      setTimeout(() => {
        this.pollStatus();
      }, 2000); // 每2秒获取一次状态
    }
  }
}
</script>

<style scoped>
.api-test-demo {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.test-section {
  margin-bottom: 30px;
  padding: 15px;
  border: 1px solid #ddd;
  border-radius: 5px;
}

button {
  margin: 5px;
  padding: 8px 15px;
  background-color: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #0056b3;
}

button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.recipes-list {
  margin-top: 15px;
}

.recipe-item {
  padding: 8px;
  margin: 5px 0;
  background-color: #f8f9fa;
  border-left: 3px solid #007bff;
}

.status-info {
  margin-top: 15px;
  padding: 10px;
  background-color: #e9ecef;
  border-radius: 4px;
}

.result {
  background-color: #f8f9fa;
  padding: 10px;
  border-radius: 4px;
  min-height: 50px;
  max-height: 200px;
  overflow-y: auto;
}
</style>