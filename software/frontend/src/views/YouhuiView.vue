<template>
  <Bar_Cards :load="api.getYouhuijuan" :y-max="1.1" />
</template>

<script>
import Bar_Cards from '@/components/Bar_Cards.vue'
import api from '../api/index'
// coupon reduce rate
export default {
  name: 'YouhuiView',
  components: { Bar_Cards },
  data() {
    return { api }
  },
}
</script>
