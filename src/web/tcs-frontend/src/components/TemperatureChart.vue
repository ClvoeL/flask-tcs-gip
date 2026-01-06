<template>
  <div class="temperature-chart">
    <div class="chart-header">
      <h2>温度曲线实时监控</h2>
      <div class="chart-controls">
        <button @click="toggleRealTime" class="btn btn-sm" :class="{ active: isRealTime }">
          {{ isRealTime ? '实时更新' : '暂停' }}
        </button>
        <button @click="clearChart" class="btn btn-sm btn-secondary">清空</button>
      </div>
    </div>

    <div class="chart-container">
      <canvas ref="chartCanvas"></canvas>
    </div>

    <div class="chart-legend">
      <div class="legend-item">
        <span class="legend-color current"></span>
        <span>当前温度</span>
      </div>
      <div class="legend-item">
        <span class="legend-color target"></span>
        <span>目标温度</span>
      </div>
    </div>

    <div v-if="chartData.length === 0" class="no-data">
      <p>暂无仿真数据，请启动仿真开始采集数据</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { Chart, registerables } from 'chart.js'
import { io } from 'socket.io-client'

Chart.register(...registerables)

const props = defineProps({
  isRunning: {
    type: Boolean,
    default: false
  },
  controlMode: {
    type: String,
    default: 'AUTO'
  }
})

const emit = defineEmits(['chart-cleared'])

const chartCanvas = ref(null)
let chart = null
const chartData = ref([])
const targetTemps = ref([])
const timeLabels = ref([])
const isRealTime = ref(true)

const MAX_DATA_POINTS = 60

function initChart() {
  const ctx = chartCanvas.value.getContext('2d')

  chart = new Chart(ctx, {
    type: 'line',
    data: {
      labels: timeLabels.value,
      datasets: [
        {
          label: '当前温度 (°C)',
          data: chartData.value,
          borderColor: '#f44336',
          backgroundColor: 'rgba(244, 67, 54, 0.1)',
          borderWidth: 2,
          fill: true,
          tension: 0.4,
          pointRadius: 2,
          pointHoverRadius: 5
        },
        {
          label: '目标温度 (°C)',
          data: targetTemps.value,
          borderColor: '#2196F3',
          backgroundColor: 'rgba(33, 150, 243, 0.1)',
          borderWidth: 2,
          borderDash: [5, 5],
          fill: false,
          tension: 0,
          pointRadius: 0
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      animation: {
        duration: isRealTime.value ? 0 : 300
      },
      interaction: {
        intersect: false,
        mode: 'index'
      },
      plugins: {
        legend: {
          display: false
        },
        tooltip: {
          backgroundColor: 'rgba(0, 0, 0, 0.8)',
          padding: 10,
          titleFont: { size: 14 },
          bodyFont: { size: 13 },
          callbacks: {
            label: function(context) {
              return `${context.dataset.label}: ${context.parsed.y.toFixed(1)}°C`
            }
          }
        }
      },
      scales: {
        x: {
          title: {
            display: true,
            text: '时间 (秒)',
            font: { size: 12 }
          },
          grid: {
            color: 'rgba(0, 0, 0, 0.1)'
          }
        },
        y: {
          title: {
            display: true,
            text: '温度 (°C)',
            font: { size: 12 }
          },
          min: 0,
          max: 100,
          grid: {
            color: 'rgba(0, 0, 0, 0.1)'
          }
        }
      }
    }
  })
}

function addDataPoint(temp, target) {
  const time = timeLabels.value.length + 1

  if (isRealTime.value) {
    chartData.value.push(temp)
    targetTemps.value.push(target)
    timeLabels.value.push(time)

    if (chartData.value.length > MAX_DATA_POINTS) {
      chartData.value.shift()
      targetTemps.value.shift()
      timeLabels.value.shift()

      const newLabels = []
      for (let i = 1; i <= timeLabels.value.length; i++) {
        newLabels.push(i)
      }
      timeLabels.value = newLabels
    }

    chart.update('none')
  }
}

function clearChart() {
  chartData.value = []
  targetTemps.value = []
  timeLabels.value = []

  if (chart) {
    chart.data.labels = []
    chart.data.datasets[0].data = []
    chart.data.datasets[1].data = []
    chart.update()
  }

  emit('chart-cleared')
}

function toggleRealTime() {
  isRealTime.value = !isRealTime.value
  if (chart) {
    chart.options.animation.duration = isRealTime.value ? 0 : 300
    chart.update()
  }
}

watch(() => props.isRunning, (newVal) => {
  if (!newVal) {
    isRealTime.value = true
  }
})

onMounted(() => {
  initChart()

  const socket = io('http://localhost:5000')

  socket.on('connect', () => {
    console.log('图表WebSocket已连接')
  })

  socket.on('temp_update', (data) => {
    addDataPoint(data.temp, data.target_temp)
  })

  socket.on('simulation_finished', () => {
    isRealTime.value = true
  })

  window.chartSocket = socket
})

onUnmounted(() => {
  if (chart) {
    chart.destroy()
  }
  if (window.chartSocket) {
    window.chartSocket.disconnect()
  }
})
</script>

<style scoped>
.temperature-chart {
  background: var(--color-background-soft);
  border-radius: 8px;
  padding: 20px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.chart-header h2 {
  margin: 0;
  color: var(--color-heading);
}

.chart-controls {
  display: flex;
  gap: 10px;
}

.btn {
  padding: 6px 12px;
  border: 1px solid var(--color-border);
  background: var(--color-background);
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.2s;
}

.btn:hover {
  background: var(--color-background-mute);
}

.btn.active {
  background: #4CAF50;
  border-color: #4CAF50;
  color: white;
}

.btn-secondary {
  background: #9E9E9E;
  border-color: #9E9E9E;
  color: white;
}

.chart-container {
  height: 300px;
  position: relative;
}

.chart-legend {
  display: flex;
  justify-content: center;
  gap: 30px;
  margin-top: 15px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
}

.legend-color {
  width: 20px;
  height: 4px;
  border-radius: 2px;
}

.legend-color.current {
  background: #f44336;
}

.legend-color.target {
  background: #2196F3;
  border: 1px dashed #2196F3;
  height: 0;
  border-top: 2px dashed #2196F3;
  background: none;
}

.no-data {
  text-align: center;
  padding: 40px;
  color: var(--color-text-light-2);
  font-style: italic;
}
</style>
