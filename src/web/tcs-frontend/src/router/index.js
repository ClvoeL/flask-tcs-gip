import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '../views/HomePage.vue'
import SimulationPage from '../views/SimulationPage.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: HomePage,
    meta: { title: '首页 - 温控箱仿真平台' }
  },
  {
    path: '/simulation/:objectId',
    name: 'simulation',
    component: SimulationPage,
    props: true,
    meta: { title: '仿真详情 - 温控箱仿真平台' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 设置页面标题
router.beforeEach((to, from, next) => {
  if (to.meta.title) {
    document.title = to.meta.title
  }
  next()
})

export default router
