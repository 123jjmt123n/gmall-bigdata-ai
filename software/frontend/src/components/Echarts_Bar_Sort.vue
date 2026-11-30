<template>
  <div class="chart-container">
    <div ref="chart" style="width: 560px; height: 300px"></div>
  </div>
</template>

<script>
import * as echarts from 'echarts'
// bar at top (largest index) get first color
const COLORS = ['#d84430', '#f38237', '#e2aa20', '#e26720', '#f28732', '#608289', '#0c7bdc', '#8c76d1', '#0db39e', '#f9b34c', '#d2d2d2']
export default {
  props: {
    xData: { type: Array, default: () => [1, 1, 1, 2, 5, 7] },
    yData: { type: Array, default: () => ['陕西移动', '山西移动', '北京移动', '山东移动', '河北移动', '河南移动'] },
  },
  mounted() {
    echarts.init(this.$refs.chart).setOption({
      color: ['#ffffff'],
      tooltip: { show: true },
      yAxis: {
        axisTick: { show: false },
        axisLine: { show: false },
        axisLabel: { inside: true, verticalAlign: 'bottom', lineHeight: 40, color: '#000000', formatter: (vaLue, I) => `{${I > 2 ? 'first' : 'other'}|${vaLue}}`,
          rich: { other: { color: '#000000' }, first: { color: '#000000' } } },
        data: this.yData,
      },
      xAxis: { nameTextStyle: { color: 'rgba(255, 255, 255, 0.8)', align: 'right' }, splitLine: { show: false }, axisLine: { show: false }, axisLabel: { color: 'rgba(255, 255, 255, 0.8)' } },
      grid: { top: '0%', bottom: '0%', left: '0%', right: '0%' },
      series: [{ name: '预警排行榜', barWidth: 15, type: 'bar', data: this.xData.slice(),
        itemStyle: { normal: { borderRadius: [3, 20, 20, 3], color: (p) => COLORS[p.dataIndex >= 1 && p.dataIndex <= 10 ? 10 - p.dataIndex : 10] } } }],
    })
  },
}
</script>

<style scoped>
.chart-container { display: flex; justify-content: center; align-items: center; }
</style>
