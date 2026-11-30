<template>
  <div class="home">
    <User_Analyze />
  </div>
</template>

<script>
import User_Analyze from '@/components/User_Analyze.vue'
// portrait of demo user, data come from ai part
export default {
  name: 'UserAnalyze',
  components: { User_Analyze },
}
</script>
