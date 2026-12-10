(function(){
const D=window.D,R=D.rec,$=id=>document.getElementById(id);
const V='#7b62a3',VL='#c9bddf',RK='#d4475f',INK='#2a2236';
Chart.defaults.font.family="'Source Sans 3',system-ui,sans-serif";Chart.defaults.color='#6e6480';Chart.defaults.font.size=12;
const fmt=n=>n.toLocaleString('en-US');
// glance
const doorY=D.stats.door_total;
$('h24').textContent=14;$('h25').textContent=132;
$('glance').innerHTML=[[fmt(D.stats.n),'<b>flight attendant reports</b> from 2019 to 2026'],[D.stats.door_total,'reports involve a <b>door or slide</b>'],[Math.round(D.stats.door_parked/D.stats.door_total*100)+'%','of those happened <b>while parked</b>'],['~'+D.stats.crew_inj,'reports where a <b>flight attendant was hurt</b>']].map(a=>`<div class="g"><div class="n">${a[0]}</div><p>${a[1]}</p></div>`).join('');
$('a-n').textContent=D.a220.n;
// filters
const yr=$('f-year'),ph=$('f-phase');
yr.innerHTML='<option value="all">All years</option>'+D.years.map(y=>`<option>${y}</option>`).join('');
ph.innerHTML='<option value="all">All phases</option>'+D.phases.map((p,i)=>`<option value="${i}">${p}</option>`).join('');
let grp=new Set();
const chips=$('chips');
chips.innerHTML=D.groups.map((g,i)=>`<button class="chip" data-i="${i}" aria-pressed="false">${g}</button>`).join('');
chips.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const i=+b.dataset.i;grp.has(i)?grp.delete(i):grp.add(i);b.setAttribute('aria-pressed',grp.has(i));update()});
[yr,ph,$('f-focus'),$('q')].forEach(el=>el.addEventListener('input',update));
function sel(){
 const y=yr.value,p=ph.value,f=$('f-focus').value,q=$('q').value.trim().toLowerCase();
 return R.filter(r=>(y==='all'||r[1].slice(0,4)===y)&&(p==='all'||r[3]==+p)&&(!grp.size||grp.has(r[2]))&&(f==='all'||(f==='door'?r[4]:r[5]))&&(!q||r[6].toLowerCase().includes(q)));
}
const mk=(id,cfg)=>new Chart($(id),cfg);
const base={responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}}};
const cMonth=mk('c-month',{type:'bar',data:{labels:D.months,datasets:[{data:[],backgroundColor:V,borderRadius:2}]},options:{...base,plugins:{legend:{display:false},title:{display:true,text:'Reports per month',align:'start',color:INK,font:{size:14,weight:'600'}}},scales:{x:{ticks:{maxTicksLimit:9,maxRotation:0},grid:{display:false}},y:{beginAtZero:true,grid:{color:'#ece4d8'}}}}});
const cGroup=mk('c-group',{type:'bar',data:{labels:D.groups,datasets:[{data:[],backgroundColor:V,borderRadius:3}]},options:{...base,indexAxis:'y',plugins:{legend:{display:false},title:{display:true,text:'Reports by event group',align:'start',color:INK,font:{size:14,weight:'600'}}},scales:{x:{beginAtZero:true,grid:{color:'#ece4d8'}},y:{grid:{display:false}}}}});
function update(){
 const s=sel();
 $('match').textContent=fmt(s.length)+' of '+fmt(R.length)+' reports match';
 const m={};s.forEach(r=>m[r[1]]=(m[r[1]]||0)+1);
 cMonth.data.datasets[0].data=D.months.map(x=>m[x]||0);cMonth.update('none');
 const g=D.groups.map((_,i)=>s.filter(r=>r[2]===i).length);cGroup.data.datasets[0].data=g;cGroup.update('none');
 $('rows').innerHTML=s.slice().sort((a,b)=>b[1].localeCompare(a[1])).slice(0,12).map(r=>`<tr><td>${r[0]}</td><td style="white-space:nowrap">${r[1]}</td><td><span class="tag">${D.groups[r[2]]}</span></td><td>${D.phases[r[3]]}</td><td>${r[6].replace(/</g,'&lt;')}${r[6].length>=190?'...':''}</td></tr>`).join('')||'<tr><td colspan="5">No reports match.</td></tr>';
}
update();
// static charts
const hbar=(id,obj,color)=>{const k=Object.keys(obj);mk(id,{type:'bar',data:{labels:k.map(x=>x.length>46?x.slice(0,44)+'...':x),datasets:[{data:k.map(x=>obj[x]),backgroundColor:color||V,borderRadius:3}]},options:{...base,indexAxis:'y',scales:{x:{beginAtZero:true,grid:{color:'#ece4d8'}},y:{grid:{display:false}}}}})};
mk('c-door',{type:'bar',data:{labels:D.quarters,datasets:[{data:D.door_q,backgroundColor:D.quarters.map(q=>q.startsWith('2025')?RK:VL),borderRadius:2}]},options:{...base,scales:{x:{ticks:{maxRotation:90,font:{size:10}},grid:{display:false}},y:{beginAtZero:true,grid:{color:'#ece4d8'}}}}});
const rn=(o,names)=>{const r={};Object.keys(o).forEach((k,i)=>r[names[i]]=o[k]);return r};hbar('c-dsub',rn(D.door_sub,['Armed door opened','Ground staff at door','Disarm or cross-check','Slide inflated','Door or slide failed']),V);hbar('c-inj',rn(D.crew_sub,['Struck by or against','Lifting bags or bins','Fall, slip or trip','Burn or hot liquid','Turbulence','Cart']),V);hbar('c-loc',{'Seating area':21,'Cabin jumpseat':15,'Galley':4,'Flight deck':2},V);hbar('c-hf',D.hf,V);
// SRA
const SRA=[['SRA-01','Door opened while armed, slide deploys','132 door or slide reports in 2025 vs 14 in 2024',16,'Door-mode call-out; disarm and cross-check reminder; brief ground staff','Mitigation in progress'],['SRA-02','Smoke, fumes or odor in the cabin','432 reports; 70 mention batteries or e-cigarettes',12,'Review device guidance; remind crews of response steps','Open'],['SRA-03','Crew injury: struck-by, lifting, burns','About 46 crew injury reports',9,'Quarterly injury newsletter; cart, bin and oven tips','Monitoring'],['SRA-04','Fatigue affecting cabin duties','32 reports tagged fatigue',6,'Refer to fatigue committee; compare with duty data','Open']];
$('sra').innerHTML=SRA.map(r=>`<tr><td>${r[0]}</td><td style="white-space:nowrap">${r[1]}</td><td>${r[2]}</td><td class="${r[3]>=15?'hi':r[3]>=8?'md':''}">${r[3]}</td><td>${r[4]}</td><td>${r[5]}</td></tr>`).join('');
})();
