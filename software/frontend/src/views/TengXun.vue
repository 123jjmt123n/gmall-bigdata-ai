<template>
  <div>
    <iframe class="my" :src="pageUrL" frameborder="0"></iframe>
  </div>
</template>

<script>
// big screen made on tencent cloud chart
export default {
  name: 'TengXun',
  data() {
    return { pageUrL: 'http://v.yuntus.com/tcv/9E4B4D27289182e6E9fE92D0B1eB65Eb' }
  },
}
</script>

<style>
.my { width: 100%; height: 1000px; }
</style>
