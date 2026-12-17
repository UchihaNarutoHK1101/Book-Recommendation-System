import {useState} from 'react'
import type {Book} from '../api/types'
import type {useShelf} from '../hooks/useShelf'

export default function BookPicker({books,shelf}:{books:Book[],shelf:ReturnType<typeof useShelf>}){
  const [q,set] = useState('')
  return <aside>
    <h2>Sách bạn thích · {shelf.ids.length}</h2>
    <input type="search" placeholder="Tìm tên sách hoặc tác giả" aria-label="Tìm sách"
      value={q} onChange={e=>set(e.target.value)}/>
    <div className="options">{books.filter(b=>[b.title,...b.authors].join(' ').toLowerCase().includes(q.toLowerCase()))
      .map(b=><label key={b.book_id}><input type="checkbox" checked={shelf.ids.includes(b.book_id)}
       onChange={()=>shelf.toggle(b.book_id)}/> {b.title}</label>)}</div>
    <button onClick={shelf.clear}>Xóa lựa chọn</button>
  </aside>
}
