// backend address, set VUE_APP_API_BASE in .env.local when deploy
const base = {
  baseUrl: process.env.VUE_APP_API_BASE || 'http://localhost:8080',
  chengpin: '/flow/getChannelFlow',
  sangji: '/flow/getRoute',
  userchange: '/user/getUserChange',
  usertrade: '/user/getUserTrade',
  gettop: '/goods/getTops',
  jiaoyi: '/goods/getKindAndBrand',
  jiaoyisum: '/transaction/getComprehensiveStatistics',
  youhuijuan: '/coupon/getReduceRate',
  huodong: '/activity/getReduceRate',
  useranalyze: '/ai/getUserPortrait',
}
export default base
