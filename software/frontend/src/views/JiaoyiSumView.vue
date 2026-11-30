<template>
  <Bar_Cards :load="api.getJiaoyiSum" :y-max="2300" />
</template>

<script>
import Bar_Cards from '@/components/Bar_Cards.vue'
import api from '../api/index'
// trade summary of last day
export default {
  name: 'JiaoyiSumView',
  components: { Bar_Cards },
  data() {
    return { api }
  },
}
</script>
