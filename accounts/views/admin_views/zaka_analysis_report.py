# ============================================================
# ZAKA ANALYSIS / REPORT - reproduces the Excel layout using
# Contribution rows, grouped either by Member (single Jumuiya
# view) or by Community (multi/all Jumuiya summary view).
# Place in fedha/reports.py (or a reports/ module in your app).
# ============================================================

from django.db.models import Sum, Case, When, Value, DecimalField
from fedha.models import Contribution
from wanajumuiya.models import Community

MONTHS = [
    (1, 'january'), (2, 'february'), (3, 'march'), (4, 'april'),
    (5, 'may'), (6, 'june'), (7, 'july'), (8, 'august'),
    (9, 'september'), (10, 'october'), (11, 'november'), (12, 'december'),
]


def _month_sum(month_number):
    """One conditional-aggregation column per calendar month."""
    return Sum(
        Case(
            When(date__month=month_number, then='amount'),
            default=Value(0),
            output_field=DecimalField(max_digits=12, decimal_places=2),
        )
    )


def _month_annotations():
    return {label: _month_sum(num) for num, label in MONTHS}


MONTH_NAME_BY_NUM = dict(MONTHS)  # {1: 'january', 2: 'february', ...}

QUARTERS = {
    1: {'months': [1, 2, 3], 'label': 'ROBO YA KWANZA', 'cumulative_label': 'JUMLA MIEZI MITATU'},
    2: {'months': [4, 5, 6], 'label': 'ROBO YA PILI', 'cumulative_label': 'JUMLA MIEZI SITA'},
    3: {'months': [7, 8, 9], 'label': 'ROBO YA TATU', 'cumulative_label': 'JUMLA MIEZI TISA'},
    4: {'months': [10, 11, 12], 'label': 'ROBO YA NNE', 'cumulative_label': 'JUMLA KUU MIEZI KUMI NA MBILI'},
}


def _quarterly_annotations(quarter):
    """
    3 month columns for the chosen quarter, plus:
    - one subtotal column PER quarter from Q1 up through the selected quarter,
      in chronological order (quarter_1_total, quarter_2_total, ...)
    - cumulative_total: running year-to-date sum, Jan through the end of this quarter
      (mirrors 'JUMLA MIEZI SITA/TISA/KUMI NA MBILI')
    """
    months_in_quarter = QUARTERS[quarter]['months']
    last_month_in_quarter = months_in_quarter[-1]

    annotations = {MONTH_NAME_BY_NUM[m]: _month_sum(m) for m in months_in_quarter}

    # One subtotal column per quarter, Q1 -> selected quarter, in order
    for q in range(1, quarter + 1):
        annotations[f'quarter_{q}_total'] = Sum(
            Case(
                When(date__month__in=QUARTERS[q]['months'], then='amount'),
                default=Value(0),
                output_field=DecimalField(max_digits=12, decimal_places=2),
            )
        )

    annotations['cumulative_total'] = Sum(
        Case(
            When(date__month__lte=last_month_in_quarter, then='amount'),
            default=Value(0),
            output_field=DecimalField(max_digits=12, decimal_places=2),
        )
    )
    return annotations


# ------------------------------------------------------------
# 1b. SINGLE JUMUIYA - QUARTERLY  -> mirrors "ROBO YA KWANZA/PILI/..."
#     member rows for one Jumuiya, quarter's 3 months + running cumulative
# ------------------------------------------------------------
def community_quarterly_zaka_report(community_id, year, quarter):
    annotations = _quarterly_annotations(quarter)

    qs = (
        Contribution.objects
        .filter(
            contribution_type='ZAKA',
            date__year=year,
            member__household__community_id=community_id,
        )
        .values(
            'member_id',
            'member__christian_name',
            'member__family_name',
            'member__card_number',
        )
        .annotate(**annotations)
        .order_by('member__christian_name')
    )

    totals = Contribution.objects.filter(
        contribution_type='ZAKA', date__year=year,
        member__household__community_id=community_id,
    ).aggregate(**annotations)

    return {'rows': list(qs), 'totals': totals}


# ------------------------------------------------------------
# 2b. ALL / MULTIPLE JUMUIYA - QUARTERLY  -> mirrors the
#     quarterly community summary sheets, community rows +
#     quarter's 3 months + running cumulative
# ------------------------------------------------------------
def all_communities_quarterly_zaka_report(year, quarter, community_ids=None):
    annotations = _quarterly_annotations(quarter)

    base_qs = Contribution.objects.filter(contribution_type='ZAKA', date__year=year)
    if community_ids:
        base_qs = base_qs.filter(member__household__community_id__in=community_ids)

    qs = (
        base_qs.values(
            'member__household__community_id',
            'member__household__community__name',
        )
        .annotate(**annotations)
        .order_by('member__household__community__name')
    )

    totals = base_qs.aggregate(**annotations)

    return {'rows': list(qs), 'totals': totals}


# ------------------------------------------------------------
# 1. SINGLE JUMUIYA REPORT  -> mirrors one community sheet
#    (member rows, Jan-Dec columns, Jumla column)
# ------------------------------------------------------------
def community_zaka_report(community_id, year):
    qs = (
        Contribution.objects
        .filter(
            contribution_type='ZAKA',
            date__year=year,
            member__household__community_id=community_id,
        )
        .values(
            'member_id',
            'member__christian_name',
            'member__family_name',
            'member__card_number',
        )
        .annotate(**_month_annotations(), total=Sum('amount'))
        .order_by('member__christian_name')
    )

    # Grand total row at the bottom, same shape as the "JUMLA" row in the sheet
    totals = Contribution.objects.filter(
        contribution_type='ZAKA', date__year=year,
        member__household__community_id=community_id,
    ).aggregate(**_month_annotations(), total=Sum('amount'))

    return {'rows': list(qs), 'totals': totals}


# ------------------------------------------------------------
# 2. MULTIPLE / ALL JUMUIYA SUMMARY -> mirrors
#    "JUMLA YA ZAKA KWA JUMUIYA ZOTE" (community rows, Jan-Dec, Jumla)
#    Pass community_ids=None for ALL communities.
# ------------------------------------------------------------
def all_communities_zaka_report(year, community_ids=None):
    qs = Contribution.objects.filter(contribution_type='ZAKA', date__year=year)

    if community_ids:  # narrow to a chosen subset of Jumuiya
        qs = qs.filter(member__household__community_id__in=community_ids)

    qs = (
        qs.values(
            'member__household__community_id',
            'member__household__community__name',
        )
        .annotate(**_month_annotations(), total=Sum('amount'))
        .order_by('member__household__community__name')
    )

    grand_totals = (
        Contribution.objects.filter(contribution_type='ZAKA', date__year=year)
        .filter(member__household__community_id__in=community_ids) if community_ids
        else Contribution.objects.filter(contribution_type='ZAKA', date__year=year)
    )
    grand_totals = grand_totals.aggregate(**_month_annotations(), total=Sum('amount'))

    return {'rows': list(qs), 'totals': grand_totals}


# ------------------------------------------------------------
# 3. SHARED PARAM RESOLUTION - both the on-screen view and the
#    Excel export need the exact same "what did the user pick"
#    logic, so it lives in one place and both call it.
# ------------------------------------------------------------
def resolve_zaka_report(request):
    year = int(request.GET.get('year', 2026))
    selected_ids = request.GET.getlist('community')
    selected_ids = [int(c) for c in selected_ids if c.isdigit()]
    quarter_param = request.GET.get('quarter', '')  # '', '1', '2', '3', '4'

    ctx = {
        'year': year,
        'selected_communities': selected_ids,
        'selected_quarter': quarter_param,
    }

    is_single = len(selected_ids) == 1

    if quarter_param in ('1', '2', '3', '4'):
        quarter = int(quarter_param)
        ctx['period'] = 'quarterly'
        ctx['quarter_meta'] = QUARTERS[quarter]
        ctx['months'] = [
            (MONTH_NAME_BY_NUM[m], MONTH_NAME_BY_NUM[m].upper())
            for m in QUARTERS[quarter]['months']
        ]
        ctx['quarter_columns'] = [
            (f'quarter_{q}_total', QUARTERS[q]['label'])
            for q in range(1, quarter + 1)
        ]
        if is_single:
            ctx['mode'] = 'single_community'
            ctx['community'] = Community.objects.get(pk=selected_ids[0])
            ctx['report'] = community_quarterly_zaka_report(selected_ids[0], year, quarter)
        else:
            ctx['mode'] = 'community_summary'
            ctx['report'] = all_communities_quarterly_zaka_report(
                year, quarter, community_ids=selected_ids or None
            )
    else:
        ctx['period'] = 'annual'
        ctx['quarter_columns'] = []
        ctx['months'] = [(label, label.upper()) for _, label in MONTHS]
        if is_single:
            ctx['mode'] = 'single_community'
            ctx['community'] = Community.objects.get(pk=selected_ids[0])
            ctx['report'] = community_zaka_report(selected_ids[0], year)
        else:
            ctx['mode'] = 'community_summary'
            ctx['report'] = all_communities_zaka_report(
                year, community_ids=selected_ids or None
            )

    return ctx


# ------------------------------------------------------------
# 4. ON-SCREEN VIEW
# ------------------------------------------------------------
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin


class ZakaAnalysisView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/zaka_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update(resolve_zaka_report(self.request))
        ctx['communities'] = Community.objects.order_by('name')
        ctx['quarters'] = QUARTERS
        return ctx


# ------------------------------------------------------------
# 5. EXCEL EXPORT  -> same rows/totals as the screen, written
#    into a workbook styled like TAARIFA_ZA_MAKUSANYO_YA_ZAKA.xlsx
#    (yellow title block, blue header row, bold JUMLA row).
# ------------------------------------------------------------
from io import BytesIO
from django.http import HttpResponse
from django.views import View
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


class ExportZakaAnalysisExcelView(LoginRequiredMixin, View):

    TITLE_FILL = PatternFill('solid', fgColor='FFC000')       # matches your yellow title band
    HEADER_FILL = PatternFill('solid', fgColor='4472C4')      # matches your blue header row
    TOTAL_FILL = PatternFill('solid', fgColor='D9E1F2')
    THIN_BORDER = Border(*(Side(style='thin', color='B7B7B7'),) * 4)
    HEADER_FONT = Font(name='Times New Roman', bold=True, color='FFFFFF')
    TITLE_FONT = Font(name='Times New Roman', bold=True, size=13)
    BODY_FONT = Font(name='Times New Roman')
    TOTAL_FONT = Font(name='Times New Roman', bold=True)
    NUMBER_FORMAT = '#,##0'

    def get(self, request):
        ctx = resolve_zaka_report(request)

        wb = Workbook()
        ws = wb.active
        ws.title = 'Zaka Analysis'

        # ---- Column plan -----------------------------------------------
        # Leading label columns differ by mode: member rows need
        # Na./Namba Kadi/Jina; community rows need Na./Jina la Jumuiya.
        if ctx['mode'] == 'single_community':
            leading_headers = ['NA', 'NAMBA KADI', 'JINA LA MUUMINI']
        else:
            leading_headers = ['NA', 'JINA LA JUMUIYA']

        month_headers = [label for _, label in ctx['months']]

        if ctx['period'] == 'quarterly':
            trailing_headers = [f"JUMLA {label}" for _, label in ctx['quarter_columns']]
            trailing_headers.append(ctx['quarter_meta']['cumulative_label'])
            trailing_keys = [key for key, _ in ctx['quarter_columns']] + ['cumulative_total']
        else:
            trailing_headers = ['JUMLA']
            trailing_keys = ['total']

        all_headers = leading_headers + month_headers + trailing_headers
        total_cols = len(all_headers)
        month_keys = [key for key, _ in ctx['months']]

        # ---- Title block --------------------------------------------------
        subtitle = (
            f"TAARIFA YA MAKUSANYO YA ZAKA - {ctx['community'].name.upper()}"
            if ctx['mode'] == 'single_community'
            else "TAARIFA YA MAKUSANYO YA ZAKA - JUMUIYA ZOTE"
        )
        if ctx['period'] == 'quarterly':
            subtitle += f" - {ctx['quarter_meta']['label']}"

        for row_idx, text in enumerate(['PAROKIA YA EPIFANIA', subtitle, f"MWAKA {ctx['year']}"], start=1):
            ws.merge_cells(start_row=row_idx, start_column=1, end_row=row_idx, end_column=total_cols)
            cell = ws.cell(row=row_idx, column=1, value=text)
            cell.font = self.TITLE_FONT
            cell.fill = self.TITLE_FILL
            cell.alignment = Alignment(horizontal='center', vertical='center')

        # ---- Header row -----------------------------------------------
        header_row = 5
        for col_idx, header in enumerate(all_headers, start=1):
            cell = ws.cell(row=header_row, column=col_idx, value=header)
            cell.font = self.HEADER_FONT
            cell.fill = self.HEADER_FILL
            cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
            cell.border = self.THIN_BORDER

        # ---- Data rows --------------------------------------------------
        row_idx = header_row + 1
        for i, row in enumerate(ctx['report']['rows'], start=1):
            col = 1
            ws.cell(row=row_idx, column=col, value=i).border = self.THIN_BORDER
            col += 1

            if ctx['mode'] == 'single_community':
                ws.cell(row=row_idx, column=col, value=row.get('member__card_number') or '-').border = self.THIN_BORDER
                col += 1
                name = f"{row.get('member__christian_name', '')} {row.get('member__family_name', '')}".strip()
                ws.cell(row=row_idx, column=col, value=name).border = self.THIN_BORDER
                col += 1
            else:
                ws.cell(row=row_idx, column=col, value=row.get('member__household__community__name')).border = self.THIN_BORDER
                col += 1

            for key in month_keys:
                c = ws.cell(row=row_idx, column=col, value=float(row.get(key) or 0))
                c.number_format = self.NUMBER_FORMAT
                c.font = self.BODY_FONT
                c.border = self.THIN_BORDER
                col += 1

            for key in trailing_keys:
                c = ws.cell(row=row_idx, column=col, value=float(row.get(key) or 0))
                c.number_format = self.NUMBER_FORMAT
                c.font = Font(name='Times New Roman', bold=True)
                c.border = self.THIN_BORDER
                col += 1

            row_idx += 1

        # ---- Grand total row --------------------------------------------
        totals = ctx['report']['totals']
        label_span = len(leading_headers)
        ws.merge_cells(start_row=row_idx, start_column=1, end_row=row_idx, end_column=label_span)
        total_label_cell = ws.cell(row=row_idx, column=1, value='JUMLA KUU')
        total_label_cell.font = self.TOTAL_FONT
        total_label_cell.fill = self.TOTAL_FILL
        total_label_cell.border = self.THIN_BORDER

        col = label_span + 1
        for key in month_keys + trailing_keys:
            c = ws.cell(row=row_idx, column=col, value=float(totals.get(key) or 0))
            c.number_format = self.NUMBER_FORMAT
            c.font = self.TOTAL_FONT
            c.fill = self.TOTAL_FILL
            c.border = self.THIN_BORDER
            col += 1

        # ---- Column widths ------------------------------------------------
        ws.column_dimensions[get_column_letter(1)].width = 6
        name_col = 2 if ctx['mode'] != 'single_community' else 3
        ws.column_dimensions[get_column_letter(name_col)].width = 30
        for c in range(name_col + 1, total_cols + 1):
            ws.column_dimensions[get_column_letter(c)].width = 16
        ws.freeze_panes = ws.cell(row=header_row + 1, column=label_span + 1)

        # ---- Response -----------------------------------------------------
        buffer = BytesIO()
        wb.save(buffer)
        buffer.seek(0)

        filename_bits = ['zaka']
        if ctx['mode'] == 'single_community':
            filename_bits.append(ctx['community'].name.replace(' ', '_'))
        if ctx['period'] == 'quarterly':
            filename_bits.append(f"robo{ctx['quarter_meta']['label'].split()[-1]}")
        filename_bits.append(str(ctx['year']))
        filename = '_'.join(filename_bits) + '.xlsx'

        response = HttpResponse(
            buffer.read(),
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        return response