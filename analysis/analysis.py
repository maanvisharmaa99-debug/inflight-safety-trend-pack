import sys,json,re; sys.path.insert(0,'.')
exec(open('./prep.py').read())
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
comp=d['Component|Aircraft Component'].astype(str)
d['door']=comp.str.contains(r'Door|Escape Slide',case=False)
ni=n
crewre=r'flight attendant.*(injur|hurt)|i (was|got|am) (injur|hurt)|(my|her|his) (arm|back|knee|head|shoulder|hand|ankle|neck|foot|finger|leg|wrist|hip)|injured flight attendant|(c|a|b|d) flight attendant (was|got) (injur|hurt)'
d['crewinj']=(d.group=='Illness or injury')&ni.str.contains(crewre)
def ph(p):
    p=str(p)
    if p.startswith('Parked'): return 'Parked'
    if p.startswith('Taxi'): return 'Taxi'
    if any(x in p for x in ['Takeoff','Initial Climb','Climb']): return 'Takeoff and climb'
    if 'Cruise' in p: return 'Cruise'
    if any(x in p for x in ['Descent','Approach','Landing']): return 'Descent and landing'
    return 'Other or unknown'
d['ph']=d.phase.map(lambda p: ph(str(p).split(';')[0]))
months=pd.period_range('2019-01','2026-08',freq='M')
mon=d.groupby(d.ym.dt.to_period('M')).size().reindex(months,fill_value=0)
yr=d.groupby('year').size()
grp=d.groupby(['year','group']).size().unstack(fill_value=0)[pri]
qt=d.groupby('q').size()
qg=d.groupby(['q','group']).size().unstack(fill_value=0)[pri]
doorq=d[d.door].groupby('q').size().reindex(qt.index,fill_value=0)
doory=d[d.door].groupby('year').size().reindex(yr.index,fill_value=0)
dd=d[d.door]; ndd=dd.narr.str.lower()
dsub={'Armed door opened (narrative mentions armed or automatic mode)':int(ndd.str.contains(r'armed|automatic mode|arm(ed)? position').sum()),
 'Door opened by gate, ramp, catering or ground staff':int(ndd.str.contains(r'gate agent|caterer|catering|ramp|ground (crew|agent|personnel)|jet ?bridge').sum()),
 'Disarm or cross-check step missed or questioned':int(ndd.str.contains(r'disarm|cross.?check|cross check').sum()),
 'Slide inflated or deployed':int(ndd.str.contains(r'inadvertent|slide (deploy|inflat)|deployed|slide.*(inflat|deploy)').sum()),
 'Door or slide equipment failed or stuck':int(ndd.str.contains(r'would not|wouldn.t|failed|malfunction|stuck|jam').sum())}
cr=d[d.crewinj]; nc=cr.narr.str.lower()
csub={'Struck by or against an object (door, cart, seat, bin)':int(nc.str.contains(r'hit|struck|bump|slam|door').sum()),
 'Lifting bags or overhead bins':int(nc.str.contains(r'bag|luggage|lift|overhead|bin').sum()),
 'Fall, slip or trip':int(nc.str.contains(r'fell|fall\b|trip|slip').sum()),
 'Burn, hot liquid or oven':int(nc.str.contains(r'burn|hot\b|coffee|liquid|oven').sum()),
 'Turbulence':int(nc.str.contains(r'turbulen').sum()),
 'Cart':int(nc.str.contains(r'\bcart').sum())}
def vc(c,k=8):
    s=d[c].astype(str).str.split(';').explode().str.strip(); s=s[(s!='nan')&(s!='')]
    return s.value_counts().head(k)
hf=vc('hf',8); act=vc('activity',5); loc=vc('location',6); res=vc('result',8)
phs=d.ph.value_counts()
stats=dict(n=len(d),first=str(months[0]),last=str(months[-1]),yr=yr.to_dict(),grp_total=d.group.value_counts().to_dict(),
 phase=phs.to_dict(),hf=hf.to_dict(),activity=act.to_dict(),location=loc.to_dict(),result=res.to_dict(),
 door_total=int(d.door.sum()),door_by_year=doory.to_dict(),door_parked=int(((d.door)&(d.ph=='Parked')).sum()),door_sub=dsub,
 crew_inj=int(d.crewinj.sum()),crew_sub=csub,crew_phase=cr.ph.value_counts().to_dict(),crew_loc=cr.location.astype(str).value_counts().head(4).to_dict(),
 mask=int(d.t_mask.sum()),mask_by_year=d.groupby('year').t_mask.sum().to_dict(),fatigue_tag=int(d.hf.astype(str).str.contains('Fatigue').sum()),
 lith_by_year=d.groupby('year').t_lith.sum().to_dict(),smoke_by_year=grp['Smoke, fire or fumes'].to_dict(),
 q_last=qt.tail(8).to_dict())
json.dump(stats,open('out/stats.json','w'),indent=1,default=int)
# site data
G=pri
rec=[[int(r.acn),r.ym.strftime('%Y-%m'),G.index(r.group),['Parked','Taxi','Takeoff and climb','Cruise','Descent and landing','Other or unknown'].index(r.ph),int(r.door),int(r.crewinj),re.sub(r'\s+',' ',str(r.syn))[:190]] for r in d.itertuples()]
a=load(A2)
a220=dict(n=len(a),by_year=a['Time|Date'].astype(str).str[:4].value_counts().sort_index().to_dict(),
 anomalies=a['Events|Anomaly'].astype(str).str.split(';').explode().str.strip().value_counts().head(5).to_dict(),
 reporter=a['Person 1|Reporter Organization'].value_counts().to_dict())
site=dict(groups=G,phases=['Parked','Taxi','Takeoff and climb','Cruise','Descent and landing','Other or unknown'],
 months=[str(m) for m in months],monthly=mon.tolist(),years=[int(y) for y in yr.index],year_total=yr.tolist(),
 group_year={g:grp[g].tolist() for g in G},quarters=list(qt.index),door_q=doorq.tolist(),
 door_sub=dsub,crew_sub=csub,hf=hf.to_dict(),act=act.to_dict(),loc=loc.to_dict(),a220=a220,stats={k:stats[k] for k in ['n','door_total','door_parked','crew_inj','mask']},rec=rec)
json.dump(site,open('out/site.json','w'),separators=(',',':'),default=int)
# tables xlsx
with pd.ExcelWriter('out/tables.xlsx') as w:
    pd.DataFrame({'month':[str(m) for m in months],'reports':mon.values}).to_excel(w,'Monthly',index=False)
    qg.assign(total=qt).reset_index().to_excel(w,'Quarterly by event group',index=False)
    grp.assign(total=yr).reset_index().to_excel(w,'Yearly by event group',index=False)
    pd.DataFrame({'quarter':qt.index,'door_slide_reports':doorq.values}).to_excel(w,'Door and slide',index=False)
# charts for newsletters
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
INK='#2a2236';V='#7b62a3';R='#d4475f';
fig,ax=plt.subplots(figsize=(7,2.6)); ax.bar(range(len(doorq)),doorq.values,color=[R if (q>='2025Q1' and q<='2025Q4') else '#c9bddf' for q in doorq.index])
ax.set_xticks(range(len(doorq))); ax.set_xticklabels([q[2:] for q in doorq.index],rotation=90,fontsize=7); ax.set_ylabel('Reports'); ax.spines[['top','right']].set_visible(False); ax.set_title('Door and slide reports by quarter',loc='left',fontsize=10,color=INK); plt.tight_layout(); plt.savefig('out/door_q.png',dpi=200); plt.close()
fig,ax=plt.subplots(figsize=(7,2.6)); ks=list(csub.keys()); vs=[csub[k] for k in ks]; o=np.argsort(vs)
ax.barh([ks[i] for i in o],[vs[i] for i in o],color=V); ax.spines[['top','right']].set_visible(False); ax.set_title('What the injury reports describe',loc='left',fontsize=10,color=INK); plt.tight_layout(); plt.savefig('out/injury_mech.png',dpi=200); plt.close()
print(json.dumps(stats,indent=1,default=int)[:3500])
