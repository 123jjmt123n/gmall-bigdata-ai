<template>
  <div class="chart-container">
    <div ref="chart" style="width: 560px; height: 300px"></div>
  </div>
</template>

<script>
import * as echarts from 'echarts'
// user action funnel, number is percent of home page visit
const STEPS = [{ value: 100, name: 'HomeCount' }, { value: 70, name: 'GoodsDetails' }, { value: 40, name: 'CartCount' }, { value: 26, name: 'OrderCount' }, { value: 20, name: 'PaymentCount' }]
export default {
  mounted() {
    echarts.init(this.$refs.chart).setOption({
      tooltip: { trigger: 'item', formatter: '{a} <br/>{b} : {c}%' },
      toolbox: { feature: { dataView: { readOnly: false }, restore: {}, saveAsImage: {} } },
      legend: { data: ['Show', 'Click', 'Visit', 'Inquiry', 'Order'], textStyle: { color: '#ffffff' } },
      series: [{ name: 'Funnel', type: 'funnel', left: '10%', top: 60, bottom: 60, width: '80%', min: 0, max: 100, minSize: '0%', maxSize: '100%', sort: 'descending', gap: 2,
        label: { show: true, position: 'inside' }, labelLine: { length: 10, lineStyle: { width: 1, type: 'solid' } },
        itemStyle: { borderColor: '#fff', borderWidth: 1 }, emphasis: { label: { fontSize: 20 } }, data: STEPS }],
    })
  },
}
</script>

<style scoped>
.chart-container { display: flex; justify-content: center; align-items: center; }
</style>
