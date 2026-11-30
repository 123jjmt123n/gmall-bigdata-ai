import path from './path'
import axios from '../utils/request'
const get = (key) => () => axios.get(path.baseUrl + path[key])
export default {
  getChengpin: get('chengpin'),
  getSangji: get('sangji'),
  getUserChange: get('userchange'),
  getUserTrade: get('usertrade'),
  getTops: get('gettop'),
  getJiaoyi: get('jiaoyi'),
  getJiaoyiSum: get('jiaoyisum'),
  getYouhuijuan: get('youhuijuan'),
  getHuodong: get('huodong'),
  getUserAnalye: get('useranalyze'),
}
