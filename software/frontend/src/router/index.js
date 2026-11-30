import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import PieView from '../views/PieView.vue'
import SanKeyView from '../views/SanKeyView.vue'
import FunnelView from '../views/FunnelView.vue'
import TengXun from '../views/TengXun.vue'
import SortView from '../views/SortView.vue'
// path is the index of side menu in App.vue
const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/1', name: 'Bar', component: HomeView },
  { path: '/2', name: 'Line', component: () => import('../views/UserChange.vue') },
  { path: '/3', name: 'Pie', component: PieView },
  { path: '/4', name: 'SanKey', component: SanKeyView },
  { path: '/5', name: 'Funnel', component: FunnelView },
  { path: '/6', name: 'TengXun', component: TengXun },
  { path: '/7', name: 'SortView', component: SortView },
  { path: '/8', name: 'Jiaoyi', component: () => import('../views/JiaoyiView.vue') },
  { path: '/9', name: 'JiaoyiSum', component: () => import('../views/JiaoyiSumView.vue') },
  { path: '/10', name: 'Youhui', component: () => import('../views/YouhuiView.vue') },
  { path: '/11', name: 'Huodong', component: () => import('../views/HuodongView.vue') },
  { path: '/12', name: 'UserAnalyze', component: () => import('../views/UserAnalyze.vue') },
]
export default createRouter({ history: createWebHistory(process.env.BASE_URL), routes })
