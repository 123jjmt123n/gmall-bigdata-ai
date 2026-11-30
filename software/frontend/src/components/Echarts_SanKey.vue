<template>
  <div class="chart-container">
    <div ref="chart" style="width: 1200px; height: 450px"></div>
  </div>
</template>

<script>
import * as echarts from 'echarts'
// snapshot of /flow/getRoute on 2020-06-14
import snapshot from '../assets/sankey_snapshot.json'
export default {
  mounted() {
    echarts.init(this.$refs.chart).setOption({
      series: { type: 'sankey', layout: 'none', emphasis: { focus: 'adjacency' }, data: snapshot.data, links: snapshot.links, lineStyle: { color: '#000000', opacity: 0.5 } },
    })
  },
}
</script>

<style scoped>
.chart-container { display: flex; justify-content: center; align-items: center; }
</style>
