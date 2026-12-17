import type {Book} from '../api/types'
export default function BookCard({book,rank}:{book:Book,rank:number}){
  return <article><strong>{String(rank).padStart(2,'0')}</strong>
    <div>{book.title}<small>{book.authors.join(', ')}</small></div></article>
}
