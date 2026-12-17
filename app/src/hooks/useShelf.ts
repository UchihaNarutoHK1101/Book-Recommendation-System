import {useState} from 'react'

export function useShelf(){
  const [ids,set] = useState<string[]>(()=>JSON.parse(localStorage.getItem('grind-demo-v1') || '[]'))
  function save(next:string[]){
    set(next)
    localStorage.setItem('grind-demo-v1', JSON.stringify(next))
  }
  return {ids, clear:()=>save([]), toggle:(id:string)=>save(
    ids.includes(id) ? ids.filter(x=>x!==id) : [...ids,id]
  )}
}
