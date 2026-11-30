<template>
  <div class="home">
    <el-space wrap :size="15">
      <el-card class="box-card" style="width: 570px; height: 340px">
        <div class="inline-flex">User Request Aanalysis</div>
        <Echarts_Funnel />
      </el-card>
    </el-space>
  </div>
</template>

<script>
import Echarts_Funnel from '@/components/Echarts_Funnel.vue'
export default {
  name: 'FunnelView',
  components: { Echarts_Funnel },
}
</script>
