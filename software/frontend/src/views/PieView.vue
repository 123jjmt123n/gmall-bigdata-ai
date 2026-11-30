<template>
  <Bar_Cards :load="api.getUserTrade" :y-max="1100" :y-min="900" />
</template>

<script>
import Bar_Cards from '@/components/Bar_Cards.vue'
import api from '../api/index'
// new order user and new payment user, two number near 1000
export default {
  name: 'PieView',
  components: { Bar_Cards },
  data() {
    return { api }
  },
}
</script>
