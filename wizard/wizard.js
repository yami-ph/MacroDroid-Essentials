const plans={
 standard:[
  ["macro","Confirm MacroDroid is installed and licensed as intended","Manual check"],
  ["backup","Export a backup of existing macros and variables","Required before changes"],
  ["permissions","Review required Android permissions and special access","Grant only what selected macros need"],
  ["battery","Review battery optimization, autostart and background limits","Manufacturer-specific"],
  ["integrations","Configure optional email, cloud and plugin integrations","Credentials stay on device"]
 ],
 shizuku:[
  ["macro","Confirm MacroDroid is installed and licensed as intended","Manual check"],
  ["backup","Export a backup of existing macros and variables","Required before changes"],
  ["shizuku","Install Shizuku from its official distribution source","Verify package authenticity"],
  ["pair","Pair Shizuku using Android Wireless debugging","User action required; never export pairing data"],
  ["authorize","Authorize only the supported helper/application required","Review each authorization"],
  ["permissions","Review MacroDroid permissions and special access","Shizuku does not replace every permission"],
  ["battery","Review battery optimization, autostart and background limits","May need service restart after reboot"],
  ["integrations","Configure optional email, cloud and plugin integrations","Credentials stay on device"]
 ],
 root:[
  ["macro","Confirm MacroDroid is installed and licensed as intended","Manual check"],
  ["backup","Export a backup of existing macros and variables","Required before changes"],
  ["rootmgr","Verify root manager and device integrity","Never grant unknown binaries root"],
  ["authorize","Grant root only to trusted, required components","Review each authorization"],
  ["permissions","Review remaining Android permissions and special access","Root does not remove all user-consent requirements"],
  ["battery","Review battery optimization and background limits","Manufacturer-specific"],
  ["integrations","Configure optional email, cloud and plugin integrations","Credentials stay on device"]
 ]
};
const state={mode:"shizuku",done:new Set()};
const tasks=document.querySelector("#tasks"),progress=document.querySelector("#progress"),exportBtn=document.querySelector("#export"),feedback=document.querySelector("#feedback");
function render(){
 tasks.innerHTML="";
 const list=plans[state.mode];
 list.forEach(([id,label,hint])=>{
  const row=document.createElement("label");row.className="task";
  const box=document.createElement("input");box.type="checkbox";box.checked=state.done.has(state.mode+":"+id);
  box.addEventListener("change",()=>{box.checked?state.done.add(state.mode+":"+id):state.done.delete(state.mode+":"+id);update()});
  const text=document.createElement("span");text.append(document.createTextNode(label));
  const small=document.createElement("small");small.textContent=hint;text.append(small);row.append(box,text);tasks.append(row);
 });
 update();
}
function update(){
 const list=plans[state.mode];const n=list.filter(x=>state.done.has(state.mode+":"+x[0])).length;
 progress.textContent=Math.round(n/list.length*100)+"%";
 const safe=document.querySelector("#ackBackup").checked&&document.querySelector("#ackSecrets").checked;
 exportBtn.disabled=!safe;
 feedback.textContent=safe?"Safety acknowledgements complete. Export when ready.":"Complete both safety checks to export your profile.";
}
document.querySelectorAll('input[name="mode"]').forEach(el=>el.addEventListener("change",()=>{state.mode=el.value;render()}));
document.querySelectorAll(".choice").forEach(el=>el.addEventListener("click",()=>{document.querySelectorAll(".choice").forEach(x=>x.classList.remove("selected"));el.classList.add("selected")}));
document.querySelector("#ackBackup").addEventListener("change",update);
document.querySelector("#ackSecrets").addEventListener("change",update);
document.querySelector("#reset").addEventListener("click",()=>{state.done.clear();document.querySelector("#ackBackup").checked=false;document.querySelector("#ackSecrets").checked=false;render()});
exportBtn.addEventListener("click",()=>{
 const profile={formatVersion:1,product:"MacroDroid Essentials",createdAt:new Date().toISOString(),accessMethod:state.mode,completedTasks:[...state.done].filter(x=>x.startsWith(state.mode+":")).map(x=>x.split(":")[1]),safety:{existingConfigurationBackupConfirmed:true,noSecretsInProfileConfirmed:true}};
 const blob=new Blob([JSON.stringify(profile,null,2)],{type:"application/json"});
 const url=URL.createObjectURL(blob);const a=document.createElement("a");a.href=url;a.download="macrodroid-setup-profile.json";a.click();URL.revokeObjectURL(url);
 feedback.textContent="Profile exported. Keep it private if you later add any device-specific details.";
});
render();
