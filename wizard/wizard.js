const plans={
 standard:[
  ["macro","Confirm MacroDroid version 6 or newer is installed","Free or Pro; check license only for selected features"],
  ["backup","Export a backup of existing macros and variables","Required before changes"],
  ["permissions","Review required Android permissions and special access","Grant only what selected macros need"],
  ["battery","Review battery optimization, autostart and background limits","Manufacturer-specific"],
  ["integrations","Configure optional email, cloud and plugin integrations","Credentials stay on device"]
 ],
 shizuku:[
  ["macro","Confirm MacroDroid version 6 or newer is installed","Free or Pro; check license only for selected features"],
  ["backup","Export a backup of existing macros and variables","Required before changes"],
  ["shizuku","Install Shizuku from its official distribution source","Verify package authenticity"],
  ["pair","Pair Shizuku using Android Wireless debugging","User action required; never export pairing data"],
  ["authorize","Authorize only the supported helper/application required","Review each authorization"],
  ["permissions","Review MacroDroid permissions and special access","Shizuku does not replace every permission"],
  ["battery","Review battery optimization, autostart and background limits","May need service restart after reboot"],
  ["integrations","Configure optional email, cloud and plugin integrations","Credentials stay on device"]
 ],
 root:[
  ["macro","Confirm MacroDroid version 6 or newer is installed","Free or Pro; check license only for selected features"],
  ["backup","Export a backup of existing macros and variables","Required before changes"],
  ["rootmgr","Verify root manager and device integrity","Never grant unknown binaries root"],
  ["authorize","Grant root only to trusted, required components","Review each authorization"],
  ["permissions","Review remaining Android permissions and special access","Root does not remove all user-consent requirements"],
  ["battery","Review battery optimization and background limits","Manufacturer-specific"],
  ["integrations","Configure optional email, cloud and plugin integrations","Credentials stay on device"]
 ]
};
const appTasks=[
 ["version","Verify MacroDroid version","Recommended baseline: version 6 or newer"],
 ["edition","Review license-dependent features","Pro is not required for the Essentials baseline"],
 ["startup","Review launch and background behavior","Include manufacturer autostart restrictions"],
 ["battery","Review Android battery optimization","Base exemption on enabled automations"],
 ["notifications","Review MacroDroid notification channels","Keep required service/automation channels enabled"],
 ["logs","Review System Log and history retention","Balance diagnostics and storage/privacy"],
 ["defaults","Review macro defaults and interface preferences","Preserve existing choices"],
 ["accessibility","Review Accessibility service","Only enable when a selected feature requires it"],
 ["notification_access","Review Notification access","Only if notification features need it"],
 ["usage_access","Review Usage access","Only if app-usage features need it"],
 ["overlay","Review display-over-other-apps access","Only if overlays need it"],
 ["modify_settings","Review modify-system-settings access","Only if system-setting actions need it"],
 ["alarms","Review exact-alarm access","Only if scheduled automations require it"],
 ["location_devices","Review location and nearby-device permissions","Only for selected location/Bluetooth features"],
 ["backup_export","Create a MacroDroid backup","Back up macros and global variables"],
 ["backup_verify","Verify backup can be located","Keep it in a known, durable location"]
];
const globals=[
 ["g_master_enabled","Boolean","true","active"],
 ["g_security_enabled","Boolean","true","active"],
 ["g_notifications_enabled","Boolean","true","active"],
 ["g_battery_saver_active","Boolean","false","reserved"],
 ["g_charging","Boolean","false","active"],
 ["g_wifi_connected","Boolean","false","active"],
 ["g_network_type","String","Unknown","active"],
 ["g_last_alert_time","Integer","0","reserved"],
 ["g_last_backup_time","Integer","0","reserved"],
 ["g_last_security_event","String",'"" (empty)',"active"],
 ["g_automation_status","String","Normal","reserved"],
 ["g_mobile_data_enabled","Boolean","false","active"],
 ["g_network_available","Boolean","false","active"],
 ["public_ip","String","Unavailable","active"],
 ["default_path","String",'"" (configure before enabling dependent macros)',"active"],
 ["g_speech_muted","Boolean","false","active"]
];
const integrationTasks=[
 ["email_provider","Choose an email provider and supported sign-in method","Prefer provider-supported OAuth or official sign-in"],
 ["email_test","Configure and send a test email","Use an address you control; verify delivery and failure handling"],
 ["cloud_provider","Choose and authorize a cloud storage provider","Grant only the required folder and operations"],
 ["cloud_test","Test cloud upload and download","Verify the file contents and overwrite behavior"],
 ["plugin_review","Review required plugins and companion apps","Check publisher, source, permissions and license requirements"],
 ["plugin_test","Test each selected plugin action","Use a harmless trigger or action"],
 ["webhook_review","Review webhook endpoint and data exposure","Use HTTPS and narrowly scoped authentication"],
 ["secret_export_review","Remove populated secrets before export","Never export tokens, API keys or signed webhook URLs"]
];
const inventoryTasks=[
 ["device_info","Record device manufacturer, model and Android API level","Do not record serial numbers or Android IDs"],
 ["macro_inventory","Record macro names, categories and enabled state","Do not copy triggers, action bodies or private content"],
 ["global_inventory","Record global variable names and types","Never record current global values"],
 ["permission_inventory","Review Android permission and special-access states","Record granted, denied, not applicable or unknown"],
 ["integration_inventory","Record configured integration types and plugin names","Do not record account identifiers or credentials"],
 ["backup_inventory","Create and verify a MacroDroid backup","Keep the backup private and in a known location"]
];
const state={mode:"shizuku",done:new Set(),appDone:new Set(),integrationDone:new Set(),inventoryDone:new Set()};
const tasks=document.querySelector("#tasks"),progress=document.querySelector("#progress"),exportBtn=document.querySelector("#export"),feedback=document.querySelector("#feedback");
function addTask(container,id,label,hint,checked,onChange){
 const row=document.createElement("label");row.className="task";
 const box=document.createElement("input");box.type="checkbox";box.checked=checked;
 box.addEventListener("change",()=>onChange(box.checked));
 const text=document.createElement("span");text.append(document.createTextNode(label));
 const small=document.createElement("small");small.textContent=hint;text.append(small);row.append(box,text);container.append(row);
}
function render(){
 tasks.innerHTML="";
 plans[state.mode].forEach(([id,label,hint])=>addTask(tasks,id,label,hint,state.done.has(state.mode+":"+id),checked=>{checked?state.done.add(state.mode+":"+id):state.done.delete(state.mode+":"+id);update()}));
 const appContainer=document.querySelector("#appTasks");appContainer.innerHTML="";
 appTasks.forEach(([id,label,hint])=>addTask(appContainer,id,label,hint,state.appDone.has(id),checked=>{checked?state.appDone.add(id):state.appDone.delete(id);update()}));
 const rows=document.querySelector("#globalRows");rows.innerHTML="";
 globals.forEach(([name,type,value,flag])=>{const tr=document.createElement("tr");[name,type,flag==="reserved"?"Reserved":"Active",flag==="reserved"?"Not required yet":value].forEach((v,i)=>{const td=document.createElement("td");td.textContent=v;if(i===0)td.className="mono";tr.append(td)});rows.append(tr)});
 const integrationContainer=document.querySelector("#integrationTasks");integrationContainer.innerHTML="";
 integrationTasks.forEach(([id,label,hint])=>addTask(integrationContainer,id,label,hint,state.integrationDone.has(id),checked=>{checked?state.integrationDone.add(id):state.integrationDone.delete(id);update()}));
 const inventoryContainer=document.querySelector("#inventoryTasks");inventoryContainer.innerHTML="";
 inventoryTasks.forEach(([id,label,hint])=>addTask(inventoryContainer,id,label,hint,state.inventoryDone.has(id),checked=>{checked?state.inventoryDone.add(id):state.inventoryDone.delete(id);update()}));
 update();
}
function update(){
 const list=plans[state.mode],n=list.filter(x=>state.done.has(state.mode+":"+x[0])).length;
 progress.textContent=Math.round(n/list.length*100)+"%";
 const safe=document.querySelector("#ackBackup").checked&&document.querySelector("#ackSecrets").checked&&document.querySelector("#ackGlobals").checked;
 exportBtn.disabled=!safe;
 feedback.textContent=safe?"Safety acknowledgements complete. Export when ready.":"Complete all three safety acknowledgements to export your profile.";
}
document.querySelectorAll('input[name="mode"]').forEach(el=>el.addEventListener("change",()=>{state.mode=el.value;render()}));
document.querySelectorAll(".choice").forEach(el=>el.addEventListener("click",()=>{document.querySelectorAll(".choice").forEach(x=>x.classList.remove("selected"));el.classList.add("selected")}));
["#ackBackup","#ackSecrets","#ackGlobals"].forEach(id=>document.querySelector(id).addEventListener("change",update));
document.querySelector("#reset").addEventListener("click",()=>{
 state.done.clear();state.appDone.clear();state.integrationDone.clear();state.inventoryDone.clear();
 ["#ackBackup","#ackSecrets","#ackGlobals"].forEach(id=>document.querySelector(id).checked=false);
 render();
});
exportBtn.addEventListener("click",()=>{
 const profile={
  formatVersion:2,
  product:"MacroDroid Essentials",
  createdAt:new Date().toISOString(),
  accessMethod:state.mode,
  compatibility:{recommendedMacroDroid:"6+"},
  completedPreparationTasks:[...state.done].filter(x=>x.startsWith(state.mode+":")).map(x=>x.split(":")[1]),
  completedAppConfigurationTasks:[...state.appDone],
  completedIntegrationTasks:[...state.integrationDone],
  completedInventoryTasks:[...state.inventoryDone],
  manifests:{appConfiguration:"macrodroid-app-baseline@1",sharedGlobals:"macrodroid-shared-global-variables@1",integrations:"macrodroid-integrations-baseline@1",inventorySchema:"device-inventory-schema@1"},
  safety:{existingConfigurationBackupConfirmed:true,noSecretsInProfileConfirmed:true,globalConflictsReviewed:true}
 };
 const blob=new Blob([JSON.stringify(profile,null,2)],{type:"application/json"});
 const url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download="macrodroid-setup-profile.json";a.click();URL.revokeObjectURL(url);
 feedback.textContent="Profile exported. It contains checklist state and manifest references, not device credentials.";
});
render();
