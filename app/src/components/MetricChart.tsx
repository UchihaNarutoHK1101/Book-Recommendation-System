import {models,type Report} from '../api/types'
export default function MetricChart({report}:{report:Report}){
  const keys = ['ndcg','recall','precision','hit_rate']
  return <div className="scroll"><table><thead><tr><th>Model</th>
    {keys.map(k=><th key={k}>{k.toUpperCase()}@{report.k}</th>)}</tr></thead>
    <tbody>{models.map(m=><tr key={m}><td>{m}</td>
      {keys.map(k=><td key={k}>{report.metrics[m][k].toFixed(3)}
        <meter value={report.metrics[m][k]} max="1"/></td>)}</tr>)}</tbody></table></div>
}
