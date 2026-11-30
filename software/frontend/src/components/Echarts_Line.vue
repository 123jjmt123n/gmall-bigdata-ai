<script setup>
import { ref, onMounted, defineProps } from 'vue'
import * as echarts from 'echarts'
const props = defineProps({
  data: { type: Array, default: () => [['score', 'amount', 'product'], [89.3, 58.212, 'Matcha Latte'], [57.1, 78.254, 'Milk Tea'], [74.4, 41.032, 'Cheese Cocoa']] },
  xAxisName: { type: String, default: 'product' },
  yAxisName: { type: String, default: 'amount' },
  yAxisMin: { type: Number, default: 0 },
  yAxisMax: { type: Number, default: 125 },
  chartType: { type: String, default: 'line' },
})
const main = ref()
onMounted(() => {
  echarts.init(main.value, 'dark').setOption({
    legend: {},
    dataset: { source: props.data },
    tooltip: { trigger: 'axis', axisPointer: { type: 'cross' } },
    xAxis: { type: 'category', boundaryGap: false, axisTick: { alignWithLabel: true } },
    yAxis: [{ type: 'value', name: props.yAxisName, min: props.yAxisMin, max: props.yAxisMax, position: 'left', axisLabel: { formatter: '{value} 个' } }],
    series: [{ type: props.chartType, encode: { x: props.xAxisName, y: props.yAxisName } }],
  })
})
</script>

<template>
  <div ref="main" style="width: 560px; height: 300px"></div>
</template>
