import { useEffect, useState } from 'react'
import { getInventory } from '../api/vaultApi'

export default function InventoryCard() {
  const [data, setData] = useState(null)

  useEffect(() => {
    getInventory().then(res => setData(res.data))
  }, [])

  if (!data) return null

  return (
    <div className="card">
      <h3>当前库存</h3>
      <p>日期：{data.date}</p>
      <p>币种：{data.currency}</p>
      <p>面额：{data.denomination}</p>
      <p><b>库存金额：{data.amount.toLocaleString()} 元</b></p>
    </div>
  )
}
