from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
wb=Workbook(); ws=wb.active; ws.title='SRA tracker (sample)'
ws['A1']='Inflight Safety Risk Assessment (SRA) tracker: SAMPLE'; ws['A1'].font=Font(bold=True,size=14,color='4B3570')
ws['A2']='Illustrative only. Built from public NASA ASRS flight attendant reports. Owners are roles, not people. Not Breeze data or policy.'; ws['A2'].font=Font(italic=True,color='6E6480')
hdr=['ID','Hazard','Evidence in the data','Severity (1-5)','Likelihood (1-5)','Risk score','Mitigation or action','Owner (role)','Status','Target date','Close-out evidence needed']
for i,h in enumerate(hdr,1):
    c=ws.cell(row=4,column=i,value=h); c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='4B3570'); c.alignment=Alignment(wrap_text=True,vertical='center')
rows=[
('SRA-01','Door opened while armed during arrival or departure, slide deploys','132 door or slide reports in 2025 vs 14 in 2024; 131 of 183 since 2019 while parked',4,4,'Door-mode call-out before ground staff approach; add disarm and cross-check reminder to the briefing; share the trend in the monthly newsletter','Inflight Standards with Ground Operations','Mitigation in progress','Sample: 30 days','Door and slide report count falls over two quarters; ground staff briefed'),
('SRA-02','Smoke, fumes or odor in the cabin','432 reports, the largest event group; 70 mention batteries or e-cigarettes',4,3,'Review battery and device guidance in crew guide; remind crews of the report and response steps','Inflight Standards with Safety','Open','Sample: 60 days','Updated guide published; crew reminder sent'),
('SRA-03','Crew injury from struck-by, lifting or burns','About 46 crew injury reports: 23 struck-by, 19 lifting, 13 burns',3,3,'Quarterly injury newsletter; carts, bins and oven tips; review injury board findings for repeat causes','Inflight Safety liaison','Monitoring','Sample: each quarter','Injury reports by cause stay flat or fall for two quarters'),
('SRA-04','Fatigue affecting cabin duties','32 reports tagged fatigue; counts are small and need company data',3,2,'Refer to the Fatigue Event Review Committee; compare with duty and rest data before acting','Inflight liaison to FRMS group','Open','Sample: 90 days','Committee review recorded and a recommendation issued'),
]
for r,row in enumerate(rows,5):
    for c,v in enumerate(row,1):
        col=c if c<6 else c+1
        if c==5: ws.cell(row=r,column=5,value=v)
    vals=[row[0],row[1],row[2],row[3],row[4],None,row[5],row[6],row[7],row[8],row[9]]
    for c,v in enumerate(vals,1): ws.cell(row=r,column=c,value=v)
    ws.cell(row=r,column=6,value=f'=D{r}*E{r}')
    for c in range(1,12): ws.cell(row=r,column=c).alignment=Alignment(wrap_text=True,vertical='top')
for col,w in zip('ABCDEFGHIJK',[9,34,38,11,11,10,46,24,18,16,38]): ws.column_dimensions[col].width=w
ws.row_dimensions[4].height=32
ws.conditional_formatting.add('F5:F40',CellIsRule(operator='greaterThanOrEqual',formula=['15'],fill=PatternFill('solid',bgColor='F4B6C0')))
ws.conditional_formatting.add('F5:F40',CellIsRule(operator='between',formula=['8','14'],fill=PatternFill('solid',bgColor='FBE6A6')))
ws.conditional_formatting.add('F5:F40',CellIsRule(operator='lessThan',formula=['8'],fill=PatternFill('solid',bgColor='CFE8C9')))
dv=DataValidation(type='list',formula1='"Open,Mitigation in progress,Monitoring,Closed"',allow_blank=True); ws.add_data_validation(dv); dv.add('I5:I40')
ws.freeze_panes='C5'
l=wb.create_sheet('Risk key')
for r in [['Risk score = Severity x Likelihood (1 to 25)'],['15 to 25: high. Act now and brief leadership'],['8 to 14: medium. Mitigate and track'],['1 to 7: low. Monitor'],[''],['Severity: 1 minor, 3 injury or delay, 5 fatal or major damage'],['Likelihood: 1 rare, 3 occasionally, 5 frequent'],['An SRA is closed only when the close-out evidence is on file.']]: l.append(r)
l.column_dimensions['A'].width=70
src=load_workbook('out/tables.xlsx')
for s in src.sheetnames:
    t=wb.create_sheet(s[:30]); 
    for row in src[s].iter_rows(values_only=True): t.append(list(row))
    for c in t[1]: c.font=Font(bold=True)
wb.save('out/Inflight_SRA_Tracker_and_Trend_Tables_SAMPLE.xlsx')
