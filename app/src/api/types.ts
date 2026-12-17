export type Book = {book_id:string, title:string, authors:string[]}
export const models = ['popularity','content','als','hybrid'] as const
export type Model = typeof models[number]
export type Results = {rankings: Record<Model,{status:string, book_ids:string[]}>}
export type Report = {n_users:number, k:number, metrics: Record<Model,Record<string,number>>}
