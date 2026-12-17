export async function request<T>(path:string, data?:unknown):Promise<T> {
  const response = await fetch('/api/v1/'+path, data ? {
    method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(data)
  } : {})
  if (!response.ok) throw Error(String(response.status))
  return response.json()
}
