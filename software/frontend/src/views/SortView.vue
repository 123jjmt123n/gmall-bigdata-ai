<template>
  <div class="home">
    <el-space wrap :size="15">
      <el-card v-for="(chart, I) in charts" :key="I" class="box-card" style="width: 570px; height: 340px">
        <div class="inline-flex">{{ TITLES[I] }}</div>
        <Echarts_Bar_Sort :x-data="chart.xvalue" :y-data="chart.yvalue" />
      </el-card>
    </el-space>
  </div>
</template>

<script>
import Echarts_Bar_Sort from '@/components/Echarts_Bar_Sort.vue'
import api from '../api/index'
// same order as /goods/getTops: 4 cart top + brand refund + category refund
const TITLES = ['Shopping Cart Cosmetics Ranking', 'Shopping Cart Mobile Rankings', 'Shopping Cart Appliance Ranking', 'Shopping Cart Food List',
  'Each Brand Returns The Singular Ranking', 'Each Category Removed From The Singular Ranking']
export default {
  name: 'SortView',
  components: { Echarts_Bar_Sort },
  data() {
    return { charts: [], TITLES }
  },
  mounted() {
    api.getTops().then((r) => { this.charts = r.data })
  },
}
</script>
