<template>
  <div class="home">
    <el-space wrap :size="15">
      <el-card v-for="(chart, I) in charts" :key="I" class="box-card" style="width: 570px; height: 340px">
        <div class="inline-flex">{{ chart.name }}</div>
        <Echarts_Bar :data="chart.data" :y-axis-name="chart.data[0][1]" :x-axis-name="chart.data[0][0]" :chart-type="chart.type"
          :y-axis-max="yMax === null ? chart.max : yMax" :y-axis-min="yMin" />
      </el-card>
    </el-space>
  </div>
</template>

<script>
import Echarts_Bar from '@/components/Echarts_Bar.vue'
// card list of bar chart, load is api function return [{name, type, data, max}]
export default {
  name: 'Bar_Cards',
  components: { Echarts_Bar },
  props: {
    load: { type: Function, required: true },
    yMax: { type: Number, default: null },  // null = use max from backend
    yMin: { type: Number, default: 0 },
  },
  data() {
    return { charts: [] }
  },
  mounted() {
    this.load().then((r) => { this.charts = r.data })
  },
}
</script>
