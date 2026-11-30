<template>
  <div class="home">
    <el-space wrap :size="15">
      <el-card class="box-card" style="width: 1100px; height: 500px">
        <div class="inline-flex">Path Analysis</div>
        <div class="centered-container">
          <Echarts_SanKey />
        </div>
      </el-card>
    </el-space>
  </div>
</template>

<script>
import Echarts_SanKey from '@/components/Echarts_SanKey.vue'
export default {
  name: 'SanKeyView',
  components: { Echarts_SanKey },
}
</script>

<style>
.centered-container { display: flex; justify-content: center; align-items: center; }
</style>
