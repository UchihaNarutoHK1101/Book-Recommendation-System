import {models,type Book,type Results} from '../api/types'

export default function RankingTable({books,results}:{books:Book[],results:Results}){
  const ids = new Set(models.flatMap(m=>results.rankings[m].book_ids))
  return <div className="scroll"><table>
    <thead><tr><th>Sách</th>{models.map(m=><th key={m}>{m}</th>)}</tr></thead>
    <tbody>{[...ids].map(id=><tr key={id}><td>{books.find(b=>b.book_id===id)?.title}</td>
      {models.map(m=><td key={m}>{results.rankings[m].book_ids.indexOf(id)+1 || '—'}</td>)}
    </tr>)}</tbody>
  </table></div>
}
