<template>
  <div>
    <div v-for="(user, I) in res" :key="I" class="container_1">
      <el-table :data="user.tabledata" :span-method="mergeUserId" style="width: 100%" stripe>
        <el-table-column prop="name" label="UserID"></el-table-column>
        <el-table-column prop="attribute" label="Attribute"></el-table-column>
        <el-table-column prop="value" label="Value"></el-table-column>
      </el-table>
      <Echarts_Bar :data="user.bardata.data" :y-axis-name="user.bardata.data[0][1]" :x-axis-name="user.bardata.data[0][0]" :chart-type="user.bardata.type" :y-axis-max="user.bardata.max" />
      <div class="container_2">
        <div class="half"><Echarts_Pie :data="user.piedata1" /></div>
        <div class="half"><Echarts_Pie :data="user.piedata2" /></div>
      </div>
      <div style="height: 70px"></div>
    </div>
  </div>
</template>

<script>
import Echarts_Bar from '@/components/Echarts_Bar.vue'
import Echarts_Pie from '@/components/Echarts_Pie.vue'
import api from '../api/index'
// one user has 8 attribute row, UserID cell span all of them
const ATTR_ROWS = 8
export default {
  name: 'User_Analyze',
  components: { Echarts_Bar, Echarts_Pie },
  data() {
    return { res: [] }
  },
  mounted() {
    api.getUserAnalye().then((r) => { this.res = r.data })
  },
  methods: {
    mergeUserId({ rowIndex, columnIndex }) {
      if (columnIndex === 0) return rowIndex === 0 ? { rowspan: ATTR_ROWS, colspan: 1 } : { rowspan: 0, colspan: 0 }
    },
  },
}
</script>

<style>
.container_1 { display: flex; flex-direction: column; justify-content: center; align-items: center; height: 100vh; border-top: 1px solid #000; }
.container_2 { display: flex; }
.half { width: 50%; height: 280px; border: 1px solid black; }
</style>
