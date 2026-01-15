import { useEffect } from 'react'
import * as echarts from 'echarts'
import { getForecast } from '../api/vaultApi'

export default function ForecastChart() {
  useEffect(() => {
    getForecast().then(res => {
      const chart = echarts.init(document.getElementById('forecastChart'))
      chart.setOption({
        title: { text: '未来30天库存预测' },
        tooltip: {},
        xAxis: {
          type: 'category',
          data: Array.from({ length: 30 }, (_, i) => `第${i + 1}天`)
        },
        yAxis: { type: 'value' },
        series: [{
          type: 'line',
          data: res.data.forecast
        }]
      })
    })
  }, [])

  return <div id="forecastChart" style={{ height: 400 }} />
}
