<template>
  <Bar_Cards :load="api.getJiaoyi" />
</template>

<script>
import Bar_Cards from '@/components/Bar_Cards.vue'
import api from '../api/index'
// order and people of every brand (30 days) and category (7 days)
export default {
  name: 'JiaoyiView',
  components: { Bar_Cards },
  data() {
    return { api }
  },
}
</script>
