import sys,re,json; sys.path.insert(0,'.')
from load import *
import pandas as pd, numpy as np
d=load(FA)
d=d.rename(columns={' |ACN':'acn','Time|Date':'date','Aircraft 1|Flight Phase':'phase','Person 1|Cabin Activity':'activity','Person 1|Location In Aircraft':'location','Person 1|Human Factors':'hf','Events|Anomaly':'anomaly','Events|Result':'result','Events|Were Passengers Involved In Event':'pax','Assessments|Primary Problem':'primary','Assessments|Contributing Factors / Situations':'contrib','Report 1|Narrative':'narr','Report 1|Synopsis':'syn','Aircraft 1|Make Model Name':'model','Events|Detector':'detector'})
d['ym']=pd.to_datetime(d['date'].astype(str),format='%Y%m')
d['year']=d.ym.dt.year; d['q']=d.ym.dt.to_period('Q').astype(str)
def grp(a):
    a=str(a)
    if 'Smoke / Fire' in a: return 'Smoke, fire or fumes'
    if 'Illness / Injury' in a: return 'Illness or injury'
    if 'Passenger Misconduct' in a: return 'Passenger misconduct'
    if 'Hazardous Material' in a: return 'Hazardous materials'
    if 'Aircraft Equipment' in a: return 'Equipment problem'
    if 'Published Material / Policy' in a or 'Procedural FAR' in a or 'Procedural Other' in a or 'Procedural Maintenance' in a: return 'Procedure or policy deviation'
    return 'Other'
# a report can have several anomalies; use primary = first in list by priority
pri=['Smoke, fire or fumes','Illness or injury','Passenger misconduct','Hazardous materials','Equipment problem','Procedure or policy deviation','Other']
def gset(a): 
    s={grp(x.strip()) for x in str(a).split(';')}
    return s
d['gs']=d.anomaly.map(gset)
d['group']=d.gs.map(lambda s: next((p for p in pri if p in s),'Other'))
n=d.narr.str.lower()
d['t_turb']=n.str.contains(r'turbulen')
d['t_mask']=n.str.contains(r'\bmask|covid')
d['t_fatigue']=n.str.contains(r'fatigue|exhaust|sleep deprived|too tired|duty day')|d.hf.astype(str).str.contains('Fatigue')
d['t_lith']=n.str.contains(r'lithium|battery|power bank|vape|e-cig')
d['t_cart']=n.str.contains(r'\bcart\b|galley')
d['t_door']=n.str.contains(r'\bdoor|slide|disarm|cross.?check')
