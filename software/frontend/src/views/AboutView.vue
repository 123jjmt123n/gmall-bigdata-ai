<template>
  <div class="home">
    <el-space wrap :size="15">
      <el-card v-for="I in 4" :key="I" class="box-card" style="width: 570px; height: 340px">
        <div class="inline-flex">这是个什么图</div>
        <Echarts_Line />
      </el-card>
    </el-space>
  </div>
</template>

<script>
import Echarts_Line from '@/components/Echarts_Line.vue'
// demo page of line chart, not in router
export default {
  name: 'AboutView',
  components: { Echarts_Line },
}
</script>
