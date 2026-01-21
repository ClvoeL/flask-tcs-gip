<template>
  <div class="app-container">
    <!-- 路由视图组件，用于显示当前路由对应的页面 -->
    <router-view />
  </div>
</template>

<script setup>
// 路由视图组件，不需要额外的逻辑
// 所有页面内容都通过路由来管理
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
</style>