<template>
  <Bar_Cards :load="api.getHuodong" :y-max="0.1" />
</template>

<script>
import Bar_Cards from '@/components/Bar_Cards.vue'
import api from '../api/index'
// activity reduce rate
export default {
  name: 'HuodongView',
  components: { Bar_Cards },
  data() {
    return { api }
  },
}
</script>
