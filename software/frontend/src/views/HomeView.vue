<template>
  <Bar_Cards :load="api.getChengpin" />
</template>

<script>
import Bar_Cards from '@/components/Bar_Cards.vue'
import api from '../api/index'
// channel flow: visitor, session, stay time, page count, bounce rate
export default {
  name: 'HomeView',
  components: { Bar_Cards },
  data() {
    return { api }
  },
}
</script>
