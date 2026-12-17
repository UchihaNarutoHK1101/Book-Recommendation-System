import RankingTable from '../components/RankingTable'
import type {Book,Results} from '../api/types'
export default function Compare(props:{books:Book[],results:Results}){
  if(props.results.rankings.als.status!=='ok') return <p>Chọn ít nhất một cuốn để so sánh.</p>
  return <section><p>Vị trí của sách trong từng danh sách. Dấu — nghĩa là ngoài Top K.</p>
    <RankingTable {...props}/></section>
}
