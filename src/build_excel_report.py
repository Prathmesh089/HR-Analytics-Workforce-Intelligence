import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L


def build_workbook(src, dest):
    df = pd.read_csv(src)
    n_rows = len(df)
    last = n_rows + 1

    F = 'Arial'
    hdr_font = Font(name=F, bold=True, color='FFFFFF')
    hdr_fill = PatternFill('solid', fgColor='1F4E78')
    body = Font(name=F)
    bold = Font(name=F, bold=True)
    thin = Side(style='thin', color='BFBFBF')
    box = Border(left=thin, right=thin, top=thin, bottom=thin)
    tot_fill = PatternFill('solid', fgColor='DDEBF7')
    note_font = Font(name=F, italic=True, color='595959')

    wb = Workbook()
    ws_dash = wb.active
    ws_dash.title = 'Dashboard'
    ws_impact_placeholder = None
    ws_find = wb.create_sheet('Findings')

    data_cols = ['EmpID', 'Age', 'AgeGroup', 'Attrition', 'BusinessTravel', 'Department', 'DistanceFromHome', 'Education',
                 'EducationField', 'Gender', 'JobLevel', 'JobRole', 'JobSatisfaction', 'MaritalStatus', 'MonthlyIncome',
                 'SalarySlab', 'OverTime', 'PercentSalaryHike', 'PerformanceRating', 'StockOptionLevel', 'TotalWorkingYears',
                 'WorkLifeBalance', 'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion', 'YearsWithCurrManager',
                 'EnvironmentSatisfaction', 'RelationshipSatisfaction', 'NumCompaniesWorked', 'TrainingTimesLastYear']
    calc_cols = ['Attrition_Flag', 'Tenure_Band', 'Satisfaction_Score']
    col = {name: L(i + 1) for i, name in enumerate(data_cols + calc_cols)}

    def R(name):
        return f"Data!${col[name]}$2:${col[name]}${last}"

    def header(ws, row, labels, start=1):
        for j, text in enumerate(labels):
            c = ws.cell(row=row, column=start + j, value=text)
            c.font = hdr_font
            c.fill = hdr_fill
            c.border = box
            c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)

    def style(ws, r1, r2, c1, c2, fmts):
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                cell = ws.cell(row=r, column=c)
                cell.font = body
                cell.border = box
                if c in fmts:
                    cell.number_format = fmts[c]

    def title(ws, text, sub=None):
        ws['A1'] = text
        ws['A1'].font = Font(name=F, bold=True, size=16, color='1F4E78')
        if sub:
            ws['A2'] = sub
            ws['A2'].font = note_font

    sheet_info = {}

    def category_sheet(name, label, field, categories, chart_title, horizontal=False):
        ws = wb.create_sheet(name)
        title(ws, 'Attrition by ' + label, 'All values are live formulas on the Data sheet (SUMPRODUCT matches the exact category text)')
        header(ws, 4, [label, 'Headcount', 'Leavers', 'Attrition Rate', 'Share of All Leavers', 'Avg Monthly Income', 'Avg Years at Company'])
        total = 5 + len(categories)
        for i, cat in enumerate(categories):
            r = 5 + i
            ws.cell(r, 1, cat)
            ws.cell(r, 2, f'=SUMPRODUCT(--({R(field)}=A{r}))')
            ws.cell(r, 3, f'=SUMPRODUCT(({R(field)}=A{r})*{R("Attrition_Flag")})')
            ws.cell(r, 4, f'=IF(B{r}=0,0,C{r}/B{r})')
            ws.cell(r, 5, f'=IF(C${total}=0,0,C{r}/C${total})')
            ws.cell(r, 6, f'=IF(B{r}=0,0,SUMPRODUCT(({R(field)}=A{r})*{R("MonthlyIncome")})/B{r})')
            ws.cell(r, 7, f'=IF(B{r}=0,0,SUMPRODUCT(({R(field)}=A{r})*{R("YearsAtCompany")})/B{r})')
        ws.cell(total, 1, 'Total')
        ws.cell(total, 2, f'=SUM(B5:B{total - 1})')
        ws.cell(total, 3, f'=SUM(C5:C{total - 1})')
        ws.cell(total, 4, f'=C{total}/B{total}')
        ws.cell(total, 5, f'=SUM(E5:E{total - 1})')
        ws.cell(total, 6, f'=AVERAGE({R("MonthlyIncome")})')
        ws.cell(total, 7, f'=AVERAGE({R("YearsAtCompany")})')
        style(ws, 5, total, 1, 7, {2: '#,##0', 3: '#,##0', 4: '0.0%', 5: '0.0%', 6: '#,##0', 7: '0.0'})
        for c in range(1, 8):
            ws.cell(total, c).font = bold
            ws.cell(total, c).fill = tot_fill
        ws.column_dimensions['A'].width = 28
        for c in 'BCDEFG':
            ws.column_dimensions[c].width = 16
        ws.row_dimensions[4].height = 32
        ch = BarChart()
        ch.type = 'bar' if horizontal else 'col'
        ch.title = chart_title
        ch.style = 10
        ch.add_data(Reference(ws, min_col=4, min_row=4, max_row=total - 1), titles_from_data=True)
        ch.set_categories(Reference(ws, min_col=1, min_row=5, max_row=total - 1))
        ch.legend = None
        ch.roundedCorners = False
        ch.x_axis.delete = False
        ch.y_axis.delete = False
        ch.y_axis.number_format = '0%'
        ch.height = 9
        ch.width = 17
        ws.add_chart(ch, 'I4')
        sheet_info[name] = (ws, total - 1)
        return ws

    by_size = lambda field: df[field].value_counts().index.tolist()
    category_sheet('By_Department', 'Department', 'Department', by_size('Department'), 'Attrition Rate by Department')
    category_sheet('By_JobRole', 'Job Role', 'JobRole', by_size('JobRole'), 'Attrition Rate by Job Role', True)
    category_sheet('By_AgeGroup', 'Age Group', 'AgeGroup', ['18-25', '26-35', '36-45', '46-55', '55+'], 'Attrition Rate by Age Group')
    category_sheet('By_SalarySlab', 'Salary Slab', 'SalarySlab', ['Upto 5k', '5k-10k', '10k-15k', '15k+'], 'Attrition Rate by Salary Slab')
    category_sheet('By_EducationField', 'Education Field', 'EducationField', by_size('EducationField'), 'Attrition Rate by Education Field', True)
    category_sheet('By_Tenure', 'Years at Company', 'Tenure_Band', ['0-1', '2-5', '6-10', '11-20', '20+'], 'Attrition Rate by Tenure')
    category_sheet('By_OverTime', 'OverTime', 'OverTime', ['Yes', 'No'], 'Attrition Rate: Overtime vs No Overtime')
    category_sheet('By_BusinessTravel', 'Business Travel', 'BusinessTravel', ['Non-Travel', 'Travel_Rarely', 'Travel_Frequently'], 'Attrition Rate by Business Travel')
    category_sheet('By_MaritalStatus', 'Marital Status', 'MaritalStatus', ['Single', 'Married', 'Divorced'], 'Attrition Rate by Marital Status')
    category_sheet('By_JobSatisfaction', 'Job Satisfaction (1=Low, 4=Very High)', 'JobSatisfaction', [1, 2, 3, 4], 'Attrition Rate by Job Satisfaction')
    category_sheet('By_StockOption', 'Stock Option Level', 'StockOptionLevel', [0, 1, 2, 3], 'Attrition Rate by Stock Option Level')

    ws = wb.create_sheet('Role_x_OverTime')
    title(ws, 'Attrition Rate by Job Role and OverTime', 'Darker red = higher attrition')
    roles = by_size('JobRole')
    header(ws, 4, ['Job Role', 'OverTime = Yes', 'OverTime = No', 'Gap (pts)'])
    for i, role in enumerate(roles):
        r = 5 + i
        ws.cell(r, 1, role)
        for j, flag in enumerate(['Yes', 'No']):
            ws.cell(r, 2 + j, f'=IFERROR(SUMPRODUCT(({R("JobRole")}=$A{r})*({R("OverTime")}="{flag}")*{R("Attrition_Flag")})/SUMPRODUCT(({R("JobRole")}=$A{r})*({R("OverTime")}="{flag}")),0)')
        ws.cell(r, 4, f'=B{r}-C{r}')
    style(ws, 5, 4 + len(roles), 1, 4, {2: '0.0%', 3: '0.0%', 4: '0.0%'})
    ws.conditional_formatting.add(f'B5:C{4 + len(roles)}', ColorScaleRule(start_type='min', start_color='FFFFFF', end_type='max', end_color='F8696B'))
    ws.column_dimensions['A'].width = 28
    for c in 'BCD':
        ws.column_dimensions[c].width = 18

    ws = wb.create_sheet('Assumptions_Impact')
    title(ws, 'Business Impact: Cost of Attrition and Retention Scenario', 'Blue cells are inputs - change them and every number on this sheet updates')
    header(ws, 4, ['Assumption', 'Value', 'Notes'])
    inputs = [('Replacement cost (% of annual salary)', 0.5, '0%', 'Recruiting, onboarding and lost productivity; 50% is a common rule of thumb, not a fact from the data'),
              ('Share of overtime attrition gap closed', 0.5, '0%', 'Scenario: how much of the overtime vs no-overtime gap a retention programme closes'),
              ('Months per year', 12, '0', 'Converts monthly income into annual salary')]
    for i, (label, value, fmt, note) in enumerate(inputs):
        ws.cell(5 + i, 1, label)
        ws.cell(5 + i, 2, value)
        ws.cell(5 + i, 3, note)
    style(ws, 5, 7, 1, 3, {})
    input_fill = PatternFill('solid', fgColor='FFF2CC')
    for i, (label, value, fmt, note) in enumerate(inputs):
        cell = ws.cell(5 + i, 2)
        cell.number_format = fmt
        cell.font = Font(name=F, bold=True, color='0000FF')
        cell.fill = input_fill

    header(ws, 9, ['Cost of attrition (all leavers)', 'Value'])
    flag_r, inc_r, ot_r = R('Attrition_Flag'), R('MonthlyIncome'), R('OverTime')
    rows = [('Leavers', f'=SUM({flag_r})', '#,##0'),
            ('Total annual salary of leavers', f'=SUMPRODUCT({flag_r},{inc_r})*$B$7', '#,##0'),
            ('Average annual salary per leaver', '=IFERROR(B11/B10,0)', '#,##0'),
            ('Estimated replacement cost', '=B11*$B$5', '#,##0'),
            ('Replacement cost per leaver', '=IFERROR(B13/B10,0)', '#,##0'),
            ('Leaver salary as % of total payroll', f'=B11/(SUM({inc_r})*$B$7)', '0.0%')]
    for i, (label, formula, fmt) in enumerate(rows):
        ws.cell(10 + i, 1, label)
        ws.cell(10 + i, 2, formula)
    style(ws, 10, 15, 1, 2, {2: '#,##0'})
    ws['B15'].number_format = '0.0%'
    ws['B13'].font = bold

    header(ws, 18, ['Job Role', 'Headcount', 'Leavers', 'Attrition Rate', 'Annual Salary of Leavers', 'Replacement Cost', 'Share of Cost'])
    roles_cost = df['JobRole'].value_counts().index.tolist()
    first, last_role = 19, 18 + len(roles_cost)
    for i, role in enumerate(roles_cost):
        r = first + i
        ws.cell(r, 1, role)
        ws.cell(r, 2, f'=SUMPRODUCT(--({R("JobRole")}=A{r}))')
        ws.cell(r, 3, f'=SUMPRODUCT(({R("JobRole")}=A{r})*{flag_r})')
        ws.cell(r, 4, f'=IFERROR(C{r}/B{r},0)')
        ws.cell(r, 5, f'=SUMPRODUCT(({R("JobRole")}=A{r})*{flag_r}*{inc_r})*$B$7')
        ws.cell(r, 6, f'=E{r}*$B$5')
        ws.cell(r, 7, f'=IFERROR(F{r}/F${last_role + 1},0)')
    tr = last_role + 1
    ws.cell(tr, 1, 'Total')
    for c in (2, 3, 5, 6, 7):
        ws.cell(tr, c, f'=SUM({L(c)}{first}:{L(c)}{last_role})')
    ws.cell(tr, 4, f'=IFERROR(C{tr}/B{tr},0)')
    style(ws, first, tr, 1, 7, {2: '#,##0', 3: '#,##0', 4: '0.0%', 5: '#,##0', 6: '#,##0', 7: '0.0%'})
    for c in range(1, 8):
        ws.cell(tr, c).font = bold
        ws.cell(tr, c).fill = tot_fill
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Estimated Replacement Cost by Job Role'
    ch.style = 10
    ch.add_data(Reference(ws, min_col=6, min_row=18, max_row=last_role), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=first, max_row=last_role))
    ch.legend = None
    ch.roundedCorners = False
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.height = 9
    ch.width = 16
    ws.add_chart(ch, 'I4')

    s0 = tr + 3
    header(ws, s0, ['Overtime retention scenario', 'Value'])
    scen = [('Employees working overtime', f'=COUNTIF({ot_r},"Yes")', '#,##0'),
            ('Attrition rate - overtime', '=By_OverTime!D5', '0.0%'),
            ('Attrition rate - no overtime', '=By_OverTime!D6', '0.0%'),
            ('Gap (percentage points)', f'=B{s0 + 2}-B{s0 + 3}', '0.0%'),
            ('Leavers avoided in scenario', f'=B{s0 + 1}*B{s0 + 4}*$B$6', '0.0'),
            ('Average annual salary of overtime leavers', f'=IFERROR(SUMPRODUCT(({ot_r}="Yes")*{flag_r}*{inc_r})*$B$7/SUMPRODUCT(({ot_r}="Yes")*{flag_r}),0)', '#,##0'),
            ('Estimated annual saving', f'=B{s0 + 5}*B{s0 + 6}*$B$5', '#,##0')]
    for i, (label, formula, fmt) in enumerate(scen):
        ws.cell(s0 + 1 + i, 1, label)
        ws.cell(s0 + 1 + i, 2, formula)
        ws.cell(s0 + 1 + i, 2).number_format = fmt
    style(ws, s0 + 1, s0 + 7, 1, 2, {})
    for i, (label, formula, fmt) in enumerate(scen):
        ws.cell(s0 + 1 + i, 2).number_format = fmt
    ws.cell(s0 + 7, 1).font = bold
    ws.cell(s0 + 7, 2).font = bold
    saving_cell = f'B{s0 + 7}'

    t0 = s0 + 10
    ws.cell(t0, 1, 'Sensitivity: annual saving by replacement cost (rows) and share of gap closed (columns)').font = bold
    header(ws, t0 + 1, ['Replacement cost %'])
    for j, share in enumerate([0.25, 0.5, 0.75, 1.0]):
        c = ws.cell(t0 + 1, 2 + j, share)
        c.number_format = '0%'
        c.font = Font(name=F, bold=True, color='0000FF')
        c.fill = input_fill
        c.border = box
    for i, cost in enumerate([0.3, 0.5, 0.75, 1.0]):
        r = t0 + 2 + i
        c = ws.cell(r, 1, cost)
        c.number_format = '0%'
        c.font = Font(name=F, bold=True, color='0000FF')
        c.fill = input_fill
        for j in range(4):
            ws.cell(r, 2 + j, f'=$B${s0 + 1}*$B${s0 + 4}*{L(2 + j)}${t0 + 1}*$B${s0 + 6}*$A{r}')
    style(ws, t0 + 2, t0 + 5, 2, 5, {2: '#,##0', 3: '#,##0', 4: '#,##0', 5: '#,##0'})
    ws.column_dimensions['A'].width = 40
    for c in 'BCDEFG':
        ws.column_dimensions[c].width = 18
    ws.column_dimensions['C'].width = 22
    ws.freeze_panes = 'A4'

    ws = wb.create_sheet('Data')
    header(ws, 1, data_cols + calc_cols)
    for i, record in enumerate(df[data_cols].itertuples(index=False), start=2):
        for j, value in enumerate(record, start=1):
            ws.cell(i, j, value.item() if hasattr(value, 'item') else value)
        flag, tenure, score = col['Attrition_Flag'], col['Tenure_Band'], col['Satisfaction_Score']
        yac, att = col['YearsAtCompany'], col['Attrition']
        ws[f'{flag}{i}'] = f'=IF({att}{i}="Yes",1,0)'
        ws[f'{tenure}{i}'] = f'=IF({yac}{i}<=1,"0-1",IF({yac}{i}<=5,"2-5",IF({yac}{i}<=10,"6-10",IF({yac}{i}<=20,"11-20","20+"))))'
        ws[f'{score}{i}'] = f'=ROUND(AVERAGE({col["EnvironmentSatisfaction"]}{i},{col["JobSatisfaction"]}{i},{col["RelationshipSatisfaction"]}{i},{col["WorkLifeBalance"]}{i}),2)'
    for j in range(1, len(data_cols) + len(calc_cols) + 1):
        ws.cell(1, j).alignment = Alignment(horizontal='center', wrap_text=True)
        if j > len(data_cols):
            ws.cell(1, j).fill = PatternFill('solid', fgColor='548235')
        ws.column_dimensions[L(j)].width = 17
    ws.freeze_panes = 'B2'
    ws.auto_filter.ref = f'A1:{L(len(data_cols) + len(calc_cols))}{last}'
    ws.row_dimensions[1].height = 30

    ws = ws_dash
    ws.sheet_view.showGridLines = False
    ws['A1'] = 'HR Attrition - Dashboard'
    ws['A1'].font = Font(name=F, bold=True, size=20, color='1F4E78')
    ws['A2'] = f'Source: HR_Analytics.csv, cleaned ({n_rows:,} employees). Every number is a live formula on the Data sheet.'
    ws['A2'].font = note_font
    departments = ['All'] + sorted(df['Department'].unique())
    ws['A3'] = 'Filter - Department:'
    ws['A3'].font = bold
    ws['D3'] = 'All'
    ws['D3'].fill = PatternFill('solid', fgColor='FFF2CC')
    ws['D3'].font = Font(name=F, bold=True, color='0000FF')
    ws['D3'].border = box
    ws['D3'].alignment = Alignment(horizontal='center')
    validation = DataValidation(type='list', formula1='"' + ','.join(departments) + '"', allow_blank=False)
    ws.add_data_validation(validation)
    validation.add('D3')
    ws['E3'] = '<- choose All or a department: the tiles and the two left-hand charts update'
    ws['E3'].font = note_font

    mask = f'((({R("Department")}=$D$3)+($D$3="All"))>0)'
    flag, ot = R('Attrition_Flag'), R('OverTime')
    kpis = [
        ('Employees', f'=SUMPRODUCT(--{mask})', '#,##0'),
        ('Employees Who Left', f'=SUMPRODUCT({mask}*{flag})', '#,##0'),
        ('Attrition Rate', '=IFERROR($D$6/$A$6,0)', '0.0%'),
        ('Avg Monthly Income', f'=IFERROR(SUMPRODUCT({mask}*{R("MonthlyIncome")})/$A$6,0)', '#,##0'),
        ('Avg Age', f'=IFERROR(SUMPRODUCT({mask}*{R("Age")})/$A$6,0)', '0.0'),
        ('Avg Years at Company', f'=IFERROR(SUMPRODUCT({mask}*{R("YearsAtCompany")})/$A$6,0)', '0.0'),
        ('Attrition: OverTime', f'=IFERROR(SUMPRODUCT({mask}*({ot}="Yes")*{flag})/SUMPRODUCT({mask}*({ot}="Yes")),0)', '0.0%'),
        ('Attrition: No OverTime', f'=IFERROR(SUMPRODUCT({mask}*({ot}="No")*{flag})/SUMPRODUCT({mask}*({ot}="No")),0)', '0.0%'),
    ]
    tile = PatternFill('solid', fgColor='DDEBF7')
    for i, (label, formula, fmt) in enumerate(kpis):
        c0 = 1 + (i % 4) * 3
        r0 = 5 + (i // 4) * 4
        ws.merge_cells(start_row=r0, start_column=c0, end_row=r0, end_column=c0 + 1)
        ws.merge_cells(start_row=r0 + 1, start_column=c0, end_row=r0 + 1, end_column=c0 + 1)
        a = ws.cell(r0, c0, label)
        a.font = Font(name=F, bold=True, size=10, color='595959')
        a.fill = tile
        a.alignment = Alignment(horizontal='center')
        ws.cell(r0, c0 + 1).fill = tile
        b = ws.cell(r0 + 1, c0, formula)
        b.font = Font(name=F, bold=True, size=18, color='1F4E78')
        b.fill = tile
        b.number_format = fmt
        b.alignment = Alignment(horizontal='center')
        ws.cell(r0 + 1, c0 + 1).fill = tile
    for c in range(1, 13):
        ws.column_dimensions[L(c)].width = 13
    for c in 'CFI':
        ws.column_dimensions[c].width = 3
    for c in 'NOPQ':
        ws.column_dimensions[c].width = 15

    ws['N3'] = 'Chart data (follows the department filter)'
    ws['N3'].font = bold

    def live_block(top, label, field, categories):
        header(ws, top, [label, 'Headcount', 'Leavers', 'Attrition Rate'], start=14)
        for i, cat in enumerate(categories):
            r = top + 1 + i
            ws.cell(r, 14, cat)
            ws.cell(r, 15, f'=SUMPRODUCT({mask}*({R(field)}=N{r}))')
            ws.cell(r, 16, f'=SUMPRODUCT({mask}*({R(field)}=N{r})*{flag})')
            ws.cell(r, 17, f'=IFERROR(P{r}/O{r},0)')
        style(ws, top + 1, top + len(categories), 14, 17, {15: '#,##0', 16: '#,##0', 17: '0.0%'})

    live_block(5, 'Age Group', 'AgeGroup', ['18-25', '26-35', '36-45', '46-55', '55+'])
    live_block(13, 'Years at Company', 'Tenure_Band', ['0-1', '2-5', '6-10', '11-20', '20+'])

    def live_chart(text, top, count, anchor):
        ch = BarChart()
        ch.type = 'col'
        ch.title = text
        ch.style = 10
        ch.add_data(Reference(ws, min_col=17, min_row=top, max_row=top + count), titles_from_data=True)
        ch.set_categories(Reference(ws, min_col=14, min_row=top + 1, max_row=top + count))
        ch.legend = None
        ch.roundedCorners = False
        ch.x_axis.delete = False
        ch.y_axis.delete = False
        ch.y_axis.number_format = '0%'
        ch.height = 8
        ch.width = 14
        ws.add_chart(ch, anchor)

    def dash_chart(sheet, anchor, horizontal=False):
        src_ws, last_row = sheet_info[sheet]
        ch = BarChart()
        ch.type = 'bar' if horizontal else 'col'
        ch.title = src_ws['A1'].value + ' (all employees)'
        ch.style = 10
        ch.add_data(Reference(src_ws, min_col=4, min_row=4, max_row=last_row), titles_from_data=True)
        ch.set_categories(Reference(src_ws, min_col=1, min_row=5, max_row=last_row))
        ch.legend = None
        ch.roundedCorners = False
        ch.x_axis.delete = False
        ch.y_axis.delete = False
        ch.y_axis.number_format = '0%'
        ch.height = 8
        ch.width = 14
        ws.add_chart(ch, anchor)

    live_chart('Attrition Rate by Age Group (filtered)', 5, 5, 'A14')
    live_chart('Attrition Rate by Years at Company (filtered)', 13, 5, 'G14')
    dash_chart('By_JobRole', 'A31', True)
    dash_chart('By_SalarySlab', 'G31')

    ws = ws_find
    ws.sheet_view.showGridLines = False
    ws['A1'] = 'Findings and Recommendations'
    ws['A1'].font = Font(name=F, bold=True, size=16, color='1F4E78')
    header(ws, 3, ['Highlight (live formulas)', 'Group', 'Attrition Rate'])
    picks = [('Job role with highest attrition rate', 'By_JobRole'), ('Age group with highest attrition rate', 'By_AgeGroup'),
             ('Salary slab with highest attrition rate', 'By_SalarySlab'), ('Tenure band with highest attrition rate', 'By_Tenure'),
             ('Department with highest attrition rate', 'By_Department'), ('Marital status with highest attrition rate', 'By_MaritalStatus'),
             ('Stock option level with highest attrition rate', 'By_StockOption'), ('Education field with highest attrition rate', 'By_EducationField')]
    for i, (text, sheet) in enumerate(picks):
        r = 4 + i
        sws, lr = sheet_info[sheet]
        ws.cell(r, 1, text)
        ws.cell(r, 2, f'=INDEX({sheet}!$A$5:$A${lr},MATCH(MAX({sheet}!$D$5:$D${lr}),{sheet}!$D$5:$D${lr},0))')
        ws.cell(r, 3, f'=MAX({sheet}!$D$5:$D${lr})')
    r = 4 + len(picks)
    sws, lr = sheet_info['By_JobRole']
    ws.cell(r, 1, 'Job role with the most leavers')
    ws.cell(r, 2, f'=INDEX(By_JobRole!$A$5:$A${lr},MATCH(MAX(By_JobRole!$C$5:$C${lr}),By_JobRole!$C$5:$C${lr},0))')
    ws.cell(r, 3, f'=MAX(By_JobRole!$C$5:$C${lr})')
    ws.cell(r, 3).number_format = '#,##0'
    ws.cell(r + 1, 1, 'Overtime attrition rate vs no overtime (ratio)')
    ws.cell(r + 1, 2, '=By_OverTime!D5/By_OverTime!D6')
    ws.cell(r + 1, 2).number_format = '0.0"x"'
    ws.cell(r + 2, 1, 'Estimated replacement cost of attrition (assumption-driven)')
    ws.cell(r + 2, 2, '=Assumptions_Impact!B13')
    ws.cell(r + 2, 2).number_format = '#,##0'
    ws.cell(r + 3, 1, 'Estimated annual saving, overtime scenario')
    ws.cell(r + 3, 2, '=Assumptions_Impact!' + saving_cell)
    ws.cell(r + 3, 2).number_format = '#,##0'
    style(ws, 4, r + 3, 1, 3, {3: '0.0%'})
    ws.cell(r, 3).number_format = '#,##0'
    ws.cell(r + 1, 2).number_format = '0.0"x"'
    ws.cell(r + 2, 2).number_format = '#,##0'
    ws.cell(r + 3, 2).number_format = '#,##0'
    notes = [('Recommendations', None),
             ('1', 'Focus retention on the highest-attrition roles, especially entry-level sales roles.'),
             ('2', 'Review overtime workload and compensation for people working overtime.'),
             ('3', 'Strengthen onboarding and first-year support: the first years are the riskiest.'),
             ('4', 'Review pay and equity (stock options) for the lowest salary slab and junior employees.'),
             ('5', 'Use the model risk scores (Power BI) to hold stay-conversations with high-risk current employees.'),
             (None, None), ('Notes', None),
             ('Cleaning', 'Duplicates, rows missing YearsWithCurrManager and constant columns were removed in Python before this workbook was built.'),
             ('Scope', 'Attrition rate = leavers / headcount of the group. Small groups can swing widely, so read rates together with headcount.')]
    row = r + 6
    for a, b in notes:
        if a and b is None:
            ws.cell(row, 1, a).font = Font(name=F, bold=True, size=12, color='FFFFFF')
            ws.cell(row, 1).fill = hdr_fill
            ws.cell(row, 2).fill = hdr_fill
            ws.cell(row, 3).fill = hdr_fill
        elif a:
            ws.cell(row, 1, a).font = bold
            c = ws.cell(row, 2, b)
            c.font = body
        row += 1
    ws.column_dimensions['A'].width = 48
    ws.column_dimensions['B'].width = 28
    ws.column_dimensions['C'].width = 16

    order = ['Dashboard', 'Assumptions_Impact', 'Findings'] + list(sheet_info) + ['Role_x_OverTime', 'Data']
    wb._sheets = [wb[name] for name in order]
    wb.calculation.fullCalcOnLoad = True
    wb.save(dest)
