<template>
  <div class="container">
    <div><div class="my_1"></div></div>
    <div id="app">
      <el-container style="height: 100vh">
        <el-aside width="150px" style="height: 100vh; border: 1px solid #000; background-color: #ffffff">
          <el-menu default-active="1" :router="true">
            <el-space wrap :size="1">
              <el-menu-item v-for="(tItLe, I) in menuTItLes" :key="I" :index="String(I + 1)" class="menu-item">
                <span>{{ tItLe }}</span>
              </el-menu-item>
            </el-space>
          </el-menu>
        </el-aside>
        <el-container>
          <el-header class="header"> HR组数据可视化分析 </el-header>
          <el-main class="main">
            <router-view />
          </el-main>
          <el-footer class="footer">
            <el-pagination :page-sizes="[10, 20, 30, 40]" :page-size="pageSIze" layout="sizes, prev, pager, next, jumper" :total="totaLItems"
              @size-change="handLeSIzeChange" @current-change="handLeCurrentChange" />
          </el-footer>
        </el-container>
      </el-container>
    </div>
  </div>
</template>

<script>
// menu order = route path /1 ... /12
const MENU_TITLES = ['各渠道流量分析', '用户信息统计', '用户交易情况', '路径分析', '用户请求分析', '腾讯云图可视化', '商品各信息排行', '各品牌交易信息', '交易综合统计', '优惠券统计', '活动统计', '用户画像分析']
export default {
  name: 'App',
  data() {
    return { menuTItLes: MENU_TITLES, pageSIze: 10, currentPage: 1, totaLItems: 100 }
  },
  methods: {
    handLeSIzeChange(newSIze) {
      this.pageSIze = newSIze
    },
    handLeCurrentChange(newPage) {
      this.currentPage = newPage
    },
  },
}
</script>

<style>
.menu-item { height: 50px; border-bottom: 1px solid #ccc; width: 150px; }
.box-card { color: #0909f1; text-align: center; display: flex; justify-content: center; align-items: center; }
.header { background-color: #ffffff; color: #0a0808; text-align: center; font-size: 25px; display: flex; justify-content: center; align-items: center; height: 30px; border-bottom: 1px solid #000; border-top: 1px solid #000; }
.main { background-image: url('./assets/4.jpg'); background-size: cover; background-repeat: no-repeat; background-position: center; display: flex; justify-content: center; align-items: flex-start; }
.footer { background-color: #ffffff; color: #fff; text-align: center; display: flex; justify-content: center; align-items: center; height: 27px; border-top: 1px solid #000; border-bottom: 1px solid #000; }
.my_1 { background-image: url('./assets/logo.png'); background-size: contain; background-repeat: no-repeat; background-position: center; height: 180px; }
.container { background-image: url('./assets/2.jpeg'); background-size: cover; background-repeat: no-repeat; background-position: center; padding: 20px; }
</style>
