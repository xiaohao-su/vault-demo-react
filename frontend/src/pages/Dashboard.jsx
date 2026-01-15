import InventoryCard from '../components/InventoryCard'
import ForecastChart from '../components/ForecastChart'
import AlertPanel from '../components/AlertPanel'
import TransferSuggestion from '../components/TransferSuggestion'

export default function Dashboard() {
  return (
    <div style={{ padding: 24 }}>
      <h2>金库库存智能预测系统（Demo）</h2>

      <InventoryCard />
      <AlertPanel />
      <ForecastChart />
      <TransferSuggestion />
    </div>
  )
}
