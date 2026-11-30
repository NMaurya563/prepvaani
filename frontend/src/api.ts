export type User={id:number;name:string;email:string;role:string;profile:{target_role?:string;college?:string;cgpa?:number;skills?:string[]}};
let csrf='';
export const setCsrf=(token:string)=>{csrf=token};
export async function api<T=any>(path:string,method='GET',body?:unknown):Promise<T>{
 const isFile=body instanceof FormData;
 const requestCsrf=csrf;
 const response=await fetch('/api'+path,{method,credentials:'include',headers:{...(isFile?{}:{'Content-Type':'application/json'}),...(method==='GET'?{}:{'X-CSRF-Token':csrf})},body:body===undefined?undefined:isFile?body:JSON.stringify(body)});
 const data=await response.json().catch(()=>({detail:'The server returned an unreadable response.'}));
 if(response.status===401 && requestCsrf && requestCsrf===csrf && !['/auth/login','/auth/register'].includes(path)){setCsrf('');window.dispatchEvent(new Event('placement:session-expired'));}
 if(!response.ok)throw new Error(typeof data.detail==='string'?data.detail:Array.isArray(data.detail)?data.detail.map((x:any)=>x.msg).join('; '):'Request failed.');
 return data;
}
