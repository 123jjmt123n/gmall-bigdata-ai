<template>
  <Bar_Cards :load="api.getUserChange" />
</template>

<script>
import Bar_Cards from '@/components/Bar_Cards.vue'
import api from '../api/index'
// churn, back, new and active user
export default {
  name: 'UserChange',
  components: { Bar_Cards },
  data() {
    return { api }
  },
}
</script>
