<template>
  <div class="chart-container">
    <div ref="chart" style="width: 560px; height: 300px"></div>
  </div>
</template>

<script>
import * as echarts from 'echarts'
export default {
  props: {
    data: { type: Array, default: () => [{ value: 1048, name: 'Search Engine' }, { value: 735, name: 'Direct' }, { value: 580, name: 'Email' }] },
  },
  mounted() {
    echarts.init(this.$refs.chart).setOption({
      tooltip: { trigger: 'item' },
      legend: { orient: 'vertical', left: 'left', textStyle: { color: '#000000' } },
      series: [{ name: 'Access From', type: 'pie', radius: '50%', data: this.data, emphasis: { itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0, 0, 0, 0.5)' } } }],
    })
  },
}
</script>

<style scoped>
.chart-container { display: flex; justify-content: center; align-items: center; }
</style>
