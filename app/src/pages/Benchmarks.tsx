import {useEffect,useState} from 'react'
import {request} from '../api/client'
import type {Report} from '../api/types'
import MetricChart from '../components/MetricChart'

export default function Benchmarks(){
  const [report,set] = useState<Report>()
  const [error,fail] = useState(false)
  useEffect(()=>{request<Report>('benchmarks/demo').then(set).catch(()=>fail(true))},[])
  if(!report) return <p>{error?'Không tải được benchmark. Kiểm tra API.':'Đang tính điểm…'}</p>
  return <section><p>{report.n_users} hồ sơ giả lập · Chỉ dùng để kiểm tra pipeline. Chưa đánh giá trên Goodreads.</p>
    <MetricChart report={report}/></section>
}
