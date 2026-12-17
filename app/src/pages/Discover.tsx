import {useState} from 'react'
import {models,type Book,type Model,type Results} from '../api/types'
import BookCard from '../components/BookCard'

export default function Discover({books,results}:{books:Book[],results:Results}){
  const [model,set] = useState<Model>('hybrid')
  const cold = results.rankings.hybrid.status !== 'ok'
  const ids = results.rankings[cold?'popularity':model].book_ids
  return <section>
    {cold ? <p>Đang xem Popularity. Chọn sách yêu thích để cá nhân hóa.</p> :
      models.map(m=><button key={m} aria-pressed={model===m} onClick={()=>set(m)}>{m}</button>)}
    {!ids.length && <p>Bạn đã chọn hết sách trong thư viện demo.</p>}
    {ids.map((id,i)=><BookCard key={id} rank={i+1} book={books.find(b=>b.book_id===id)!}/>)}
  </section>
}
