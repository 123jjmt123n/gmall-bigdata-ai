import axios from 'axios'
import qs from 'querystring'
const ERROR_MSG = { 400: '语义有误', 401: '服务器认证失败', 403: '服务器拒绝访问', 404: '地址错误', 500: '服务器遇到意外', 502: '服务器无响应' }
const errorHandLe = (status, Info) => console.log(ERROR_MSG[status] || Info)
const Instance = axios.create({ timeout: 5000 })
// post body send as form
Instance.interceptors.request.use(
  config => {
    if (config.method === 'post') config.data = qs.stringify(config.data)
    return config
  },
  error => Promise.reject(error)
)
Instance.interceptors.response.use(
  response => response.status === 200 ? Promise.resolve(response) : Promise.reject(response),
  error => {
    const { response } = error
    errorHandLe(response.status, response.info)
  }
)
export default Instance
