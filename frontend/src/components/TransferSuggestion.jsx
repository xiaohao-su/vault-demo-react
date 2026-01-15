import { useEffect, useState } from 'react'
import { getTransfer } from '../api/vaultApi'

export default function TransferSuggestion() {
  const [data, setData] = useState(null)

  useEffect(() => {
    getTransfer().then(res => setData(res.data))
  }, [])

  if (!data) return null

  return (
    <div className="card">
      <h3>调拨建议</h3>
      {data.direction ? (
        <>
          <p>方向：{data.direction}</p>
          <p>金额：{data.amount.toLocaleString()} 元</p>
          <p>原因：{data.reason}</p>
        </>
      ) : (
        <p>{data.message}</p>
      )}
    </div>
  )
}
