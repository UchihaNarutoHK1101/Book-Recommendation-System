import {useState,useEffect} from 'react'
import {request} from './api/client'
import {models,type Book,type Results} from './api/types'
import {useShelf} from './hooks/useShelf'
import BookPicker from './components/BookPicker'
import Discover from './pages/Discover'
import Compare from './pages/Compare'
import Benchmarks from './pages/Benchmarks'

export default function App(){
  const [page,go] = useState('Discover')
  const [books,setBooks] = useState<Book[]>([])
  const [results,set] = useState<Results>()
  const [k,limit] = useState(5)
  const [error,fail] = useState(false)
  const shelf = useShelf()
  useEffect(()=>{
    let current = true
    fail(false)
    set(undefined)
    Promise.all([request<Book[]>('books'),request<Results>('recommendations',{
      liked_ids:shelf.ids,read_ids:shelf.ids,models,k
    })]).then(([b,r])=>{if(current){setBooks(b);set(r)}}).catch(()=>{if(current)fail(true)})
    return ()=>{current=false}
  },[shelf.ids,k])
  const View = page==='Discover'?Discover:Compare
  return <main><header><b>Grind / Books</b><nav>
    {['Discover','Compare','Benchmarks'].map(p=><button key={p} aria-pressed={p===page} onClick={()=>go(p)}>{p}</button>)}
  </nav></header>
  <small>DEMO · DỮ LIỆU GIẢ LẬP</small>
  <h1>{page==='Discover'?'Cuốn tiếp theo của bạn':page==='Compare'?'So sánh thứ hạng':'Kết quả thử nghiệm'}</h1>
  {page==='Benchmarks'?<Benchmarks/>:<div className="layout">
    <BookPicker books={books} shelf={shelf}/>
    <div><label>Top <select value={k} onChange={e=>limit(+e.target.value)}>
      <option>3</option><option>5</option><option>10</option></select></label>
    {error?<p role="alert">Không lấy được gợi ý. Kiểm tra API rồi tải lại trang.</p>:
      results?<View books={books} results={results}/>:<p>Đang xếp hạng…</p>}</div>
  </div>}</main>
}
