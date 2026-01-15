import { useEffect, useState } from 'react'
import { getAlert } from '../api/vaultApi'

export default function AlertPanel() {
  const [alert, setAlert] = useState(null)

  useEffect(() => {
    getAlert().then(res => setAlert(res.data))
  }, [])

  if (!alert) return null

  return (
    <div className="card">
      <h3>库存预警</h3>
      <p>状态：{alert.alert}</p>
      <p>等级：{alert.level}</p>
    </div>
  )
}
