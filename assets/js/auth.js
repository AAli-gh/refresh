const $=s=>document.querySelector(s);
const tabs=[...document.querySelectorAll("[data-auth-tab]")];
function showTab(name){tabs.forEach(b=>b.classList.toggle("active",b.dataset.authTab===name));$("#login-form").hidden=name!=="login";$("#register-form").hidden=name!=="register"}
tabs.forEach(b=>b.addEventListener("click",()=>showTab(b.dataset.authTab)));
function setMessage(form,text,error=false){const el=form.querySelector(".form-message");el.textContent=text;el.classList.toggle("error",error)}
async function login(phone,password){
  const normalized=phone.replace(/[\s-]/g,"");
  const data=await RefreshAPI.request("/auth/token/",{method:"POST",body:{phone:normalized,password}});
  RefreshAPI.saveTokens(data);
  try{const profile=await RefreshAPI.request("/auth/me/");localStorage.setItem("refresh-profile",JSON.stringify(profile))}catch{}
  const pending=localStorage.getItem("refresh-pending-product");
  if(pending){await RefreshAPI.request("/cart/",{method:"POST",body:{product_slug:pending,quantity:1}});localStorage.removeItem("refresh-pending-product")}
  const next=new URLSearchParams(location.search).get("next");
  location.href=pending?"cart.html":(next||"account.html");
}
$("#login-form").addEventListener("submit",async e=>{e.preventDefault();const f=e.currentTarget,b=f.querySelector("button");b.disabled=true;setMessage(f,"در حال ورود...");const d=Object.fromEntries(new FormData(f));try{await login(d.phone,d.password)}catch(err){setMessage(f,err.message,true)}finally{b.disabled=false}});
$("#register-form").addEventListener("submit",async e=>{e.preventDefault();const f=e.currentTarget,b=f.querySelector("button");b.disabled=true;setMessage(f,"در حال ساخت حساب...");const d=Object.fromEntries(new FormData(f));try{await RefreshAPI.request("/auth/register/",{method:"POST",body:d});await login(d.phone,d.password)}catch(err){setMessage(f,err.message,true)}finally{b.disabled=false}});
if(RefreshAPI.isAuthenticated()){const next=new URLSearchParams(location.search).get("next");location.replace(next||"account.html")}
