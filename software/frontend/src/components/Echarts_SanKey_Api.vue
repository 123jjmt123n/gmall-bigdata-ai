<template>
  <div class="chart-container">
    <div ref="chart" style="width: 560px; height: 300px"></div>
  </div>
</template>

<script>
import * as echarts from 'echarts'
// sankey from /flow/getRoute, data = node list, links = edge list
export default {
  props: {
    data: { type: Array, default: () => [] },
    links: { type: Array, default: () => [] },
  },
  mounted() {
    echarts.init(this.$refs.chart).setOption({
      series: { type: 'sankey', layout: 'none', emphasis: { focus: 'adjacency' }, data: this.data, links: this.links, lineStyle: { color: '#ffffff', opacity: 0.6 } },
    })
  },
}
</script>

<style scoped>
.chart-container { display: flex; justify-content: center; align-items: center; }
</style>
