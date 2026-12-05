(function(){
  const configured=window.REFRESH_API_BASE||localStorage.getItem("refresh-api-base")||"http://127.0.0.1:8000/api/v1";
  const base=configured.replace(/\/$/,"");
  const keys={access:"refresh-access-token",refresh:"refresh-refresh-token",profile:"refresh-profile"};
  const read=k=>{try{return localStorage.getItem(k)}catch{return null}};
  const write=(k,v)=>{try{v?localStorage.setItem(k,v):localStorage.removeItem(k)}catch{}};
  function saveTokens(data){if(data.access)write(keys.access,data.access);if(data.refresh)write(keys.refresh,data.refresh)}
  function clearAuth(){Object.values(keys).forEach(k=>write(k,null))}
  function message(data){if(!data)return "خطای نامشخص رخ داد.";if(typeof data==="string")return data;if(data.detail)return data.detail;if(data.non_field_errors)return data.non_field_errors.join("، ");return Object.entries(data).map(([k,v])=>Array.isArray(v)?v.join("، "):typeof v==="object"?message(v):String(v)).join(" · ")}
  async function refreshToken(){const token=read(keys.refresh);if(!token)return false;const res=await fetch(base+"/auth/token/refresh/",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({refresh:token})});if(!res.ok){clearAuth();return false}saveTokens(await res.json());return true}
  async function request(path,options={}){
    const headers=new Headers(options.headers||{});if(options.body&&!(options.body instanceof FormData))headers.set("Content-Type","application/json");
    const access=read(keys.access);if(access)headers.set("Authorization","Bearer "+access);
    const init={...options,headers};if(init.body&&typeof init.body!=="string"&&!(init.body instanceof FormData))init.body=JSON.stringify(init.body);
    let res;try{res=await fetch(base+path,init)}catch(e){throw new Error("ارتباط با سرور برقرار نشد. آدرس API و روشن بودن بک‌اند را بررسی کن.")}
    if(res.status===401&&read(keys.refresh)&&!options._retried){if(await refreshToken()){return request(path,{...options,_retried:true})}}
    if(res.status===204)return null;
    const type=res.headers.get("content-type")||"";const data=type.includes("json")?await res.json():await res.text();
    if(!res.ok)throw new Error(message(data)||("خطای سرور ("+res.status+")"));
    return data;
  }
  window.RefreshAPI={base,request,saveTokens,clearAuth,get access(){return read(keys.access)},get refresh(){return read(keys.refresh)},isAuthenticated(){return !!read(keys.access)},formatError:message};
})();