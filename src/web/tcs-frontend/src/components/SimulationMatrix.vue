<template>
  <div class="simulation-matrix">
    <div class="matrix-container">
      <div
        v-for="i in 100"
        :key="i"
        class="matrix-cell"
        :class="getCellClass(i)"
        @click="handleCellClick(i)"
      >
        <div class="cell-content">
          <div class="cell-number">{{ i }}</div>
          <div v-if="getObject(i)" class="cell-status" :class="getObject(i).status">
            {{ getObjectStatus(getObject(i)) }}
          </div>
          <div v-else class="cell-empty">空</div>
        </div>
        <button
          v-if="getObject(i)"
          @click.stop="handleDeleteClick(getObject(i).id)"
          class="delete-button"
          title="删除仿真对象"
        >
          ×
        </button>
      </div>
    </div>
    <div class="matrix-info">
      <p>已使用: {{ objects.length }} / 100</p>
      <div class="legend">
        <div class="legend-item">
          <span class="legend-color empty"></span>
          <span>空</span>
        </div>
        <div class="legend-item">
          <span class="legend-color idle"></span>
          <span>空闲</span>
        </div>
        <div class="legend-item">
          <span class="legend-color running"></span>
          <span>运行中</span>
        </div>
        <div class="legend-item">
          <span class="legend-color completed"></span>
          <span>已完成</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  objects: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['object-click', 'object-delete'])

// 获取单元格对应的对象
function getObject(cellNumber) {
  return props.objects.find(obj => {
    const index = props.objects.indexOf(obj)
    return index + 1 === cellNumber
  })
}

// 获取单元格的CSS类
function getCellClass(cellNumber) {
  const object = getObject(cellNumber)
  if (!object) return 'empty'
  return object.status
}

// 获取对象状态文本
function getObjectStatus(object) {
  const statusMap = {
    idle: '空闲',
    running: '运行中',
    completed: '已完成'
  }
  return statusMap[object.status] || '未知'
}

// 处理单元格点击
function handleCellClick(cellNumber) {
  const object = getObject(cellNumber)
  if (object) {
    emit('object-click', object)
  }
}

// 处理删除按钮点击
function handleDeleteClick(objectId) {
  if (confirm('确定要删除这个仿真对象吗？')) {
    emit('object-delete', objectId)
  }
}
</script>

<style scoped>
.simulation-matrix {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.matrix-container {
  display: grid;
  grid-template-columns: repeat(10, 1fr);
  grid-template-rows: repeat(10, 1fr);
  gap: 2px;
  background-color: #e0e0e0;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  padding: 2px;
  aspect-ratio: 1;
  max-width: 100%;
  overflow: hidden;
}

.matrix-cell {
  background-color: #f5f5f5;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  cursor: pointer;
  position: relative;
  transition: all 0.3s ease;
  aspect-ratio: 1;
  min-height: 40px;
}

.matrix-cell:hover {
  transform: scale(1.05);
  z-index: 10;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
}

.cell-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 5px;
  padding: 5px;
  text-align: center;
}

.cell-number {
  font-size: 12px;
  font-weight: bold;
  color: #666;
}

.cell-status {
  font-size: 11px;
  font-weight: bold;
  padding: 2px 6px;
  border-radius: 10px;
  color: white;
}

.cell-empty {
  font-size: 12px;
  color: #999;
  font-style: italic;
}

/* 单元格状态样式 */
.matrix-cell.empty {
  background-color: #f5f5f5;
  cursor: default;
}

.matrix-cell.empty:hover {
  transform: none;
  box-shadow: none;
}

.matrix-cell.idle {
  background-color: #fff3cd;
}

.cell-status.idle {
  background-color: #ffc107;
}

.matrix-cell.running {
  background-color: #d4edda;
}

.cell-status.running {
  background-color: #28a745;
}

.matrix-cell.completed {
  background-color: #d1ecf1;
}

.cell-status.completed {
  background-color: #17a2b8;
}

/* 删除按钮 */
.delete-button {
  position: absolute;
  top: 2px;
  right: 2px;
  background-color: #dc3545;
  color: white;
  border: none;
  border-radius: 50%;
  width: 18px;
  height: 18px;
  font-size: 16px;
  font-weight: bold;
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
  opacity: 0;
  transition: opacity 0.2s ease;
  line-height: 1;
}

.matrix-cell:hover .delete-button {
  opacity: 1;
}

.delete-button:hover {
  background-color: #c82333;
}

/* 矩阵信息 */
.matrix-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px;
  background-color: #f8f9fa;
  border-radius: 6px;
  font-size: 14px;
}

.legend {
  display: flex;
  gap: 15px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
}

.legend-color {
  width: 12px;
  height: 12px;
  border-radius: 2px;
}

.legend-color.empty {
  background-color: #f5f5f5;
  border: 1px solid #e0e0e0;
}

.legend-color.idle {
  background-color: #fff3cd;
  border: 1px solid #ffeaa7;
}

.legend-color.running {
  background-color: #d4edda;
  border: 1px solid #c3e6cb;
}

.legend-color.completed {
  background-color: #d1ecf1;
  border: 1px solid #bee5eb;
}

@media (max-width: 768px) {
  .matrix-container {
    gap: 1px;
  }
  
  .matrix-cell {
    border-radius: 2px;
  }
  
  .cell-number {
    font-size: 10px;
  }
  
  .cell-status, .cell-empty {
    font-size: 9px;
  }
  
  .matrix-info {
    flex-direction: column;
    gap: 10px;
  }
  
  .legend {
    flex-wrap: wrap;
    justify-content: center;
  }
}
</style>
