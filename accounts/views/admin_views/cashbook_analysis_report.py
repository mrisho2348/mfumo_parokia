# ============================================================
# CASHBOOK ANALYSIS (MAPATO NA MATUMIZI) - month / range / quarter
# + Excel/PDF exports (Mapato only, Matumizi only, or both together)
#
# Reuses (already defined earlier in the same reports.py file):
#   - QUARTERS, MONTH_NAME_BY_NUM, MONTHS        (from Zaka Analysis)
#   - ExcelReportStyleMixin, render_pdf_response  (from export_helpers.py)
#   - Workbook, timezone, LoginRequiredMixin, TemplateView, View
# ============================================================

from django.db.models import Sum, Q
from django.utils import timezone
from openpyxl import Workbook
from accounts.views.admin_views.export_helpers import ExcelReportStyleMixin, render_pdf_response
from accounts.views.admin_views.zaka_analysis_report import MONTH_NAME_BY_NUM, MONTHS, QUARTERS
from fedha.models import CashbookEntry, CashCategory
from django.views.generic import TemplateView, View
from django.contrib.auth.mixins import LoginRequiredMixin

# ------------------------------------------------------------
# 1. MONTH / RANGE  -> one column per month in the given list,
#    works for a single month (months=[3]) or any custom range
#    (months=[2,3,4]) - same function either way.
# ------------------------------------------------------------
def cashbook_pivot_report(year, months, category_type):
    annotations = {
        MONTH_NAME_BY_NUM[m]: Sum('amount', filter=Q(date__month=m))
        for m in months
    }

    base_qs = CashbookEntry.objects.filter(
        date__year=year, date__month__in=months, category__category_type=category_type
    )

    rows = (
        base_qs.values('category_id', 'category__name')
        .annotate(**annotations, total=Sum('amount'))
        .order_by('category__name')
    )

    totals = base_qs.aggregate(**annotations, total=Sum('amount'))

    return {'rows': list(rows), 'totals': totals}


# ------------------------------------------------------------
# 2. QUARTER  -> same chronological-columns behavior as Zaka
#    Analysis: quarter's own 3 months, then Robo1..RoboN subtotal
#    columns in order, then a running cumulative total.
# ------------------------------------------------------------
def cashbook_quarterly_report(year, quarter, category_type):
    months_in_quarter = QUARTERS[quarter]['months']
    last_month = months_in_quarter[-1]

    annotations = {MONTH_NAME_BY_NUM[m]: Sum('amount', filter=Q(date__month=m)) for m in months_in_quarter}
    for q in range(1, quarter + 1):
        annotations[f'quarter_{q}_total'] = Sum('amount', filter=Q(date__month__in=QUARTERS[q]['months']))
    annotations['cumulative_total'] = Sum('amount', filter=Q(date__month__lte=last_month))

    base_qs = CashbookEntry.objects.filter(date__year=year, category__category_type=category_type)

    rows = (
        base_qs.values('category_id', 'category__name')
        .annotate(**annotations)
        .order_by('category__name')
    )
    totals = base_qs.aggregate(**annotations)

    return {'rows': list(rows), 'totals': totals}


# ------------------------------------------------------------
# 3. SHARED PARAM RESOLUTION - both the on-screen view and the
#    exports need identical "what did the user pick" logic.
# ------------------------------------------------------------
def resolve_cashbook_report(request):
    year = int(request.GET.get('year', 2026))
    period = request.GET.get('period', 'range')  # 'month' | 'range' | 'quarter'

    ctx = {'year': year, 'period': period}

    if period == 'month':
        month = int(request.GET.get('month', 1))
        months = [month]
        ctx['selected_month'] = month
        ctx['months'] = [(MONTH_NAME_BY_NUM[month], MONTH_NAME_BY_NUM[month].upper())]
        ctx['quarter_columns'] = []
        income = cashbook_pivot_report(year, months, 'INCOME')
        expense = cashbook_pivot_report(year, months, 'EXPENSE')

    elif period == 'quarter':
        quarter = int(request.GET.get('quarter', 1))
        ctx['selected_quarter'] = quarter
        ctx['quarter_meta'] = QUARTERS[quarter]
        ctx['months'] = [
            (MONTH_NAME_BY_NUM[m], MONTH_NAME_BY_NUM[m].upper())
            for m in QUARTERS[quarter]['months']
        ]
        ctx['quarter_columns'] = [
            (f'quarter_{q}_total', QUARTERS[q]['label']) for q in range(1, quarter + 1)
        ]
        income = cashbook_quarterly_report(year, quarter, 'INCOME')
        expense = cashbook_quarterly_report(year, quarter, 'EXPENSE')

    else:  # 'range' - default: start=1, end=12 covers the whole year
        start_month = int(request.GET.get('start_month', 1))
        end_month = int(request.GET.get('end_month', 12))
        if start_month > end_month:
            start_month, end_month = end_month, start_month
        months = list(range(start_month, end_month + 1))
        ctx['selected_start_month'] = start_month
        ctx['selected_end_month'] = end_month
        ctx['months'] = [(MONTH_NAME_BY_NUM[m], MONTH_NAME_BY_NUM[m].upper()) for m in months]
        ctx['quarter_columns'] = []
        income = cashbook_pivot_report(year, months, 'INCOME')
        expense = cashbook_pivot_report(year, months, 'EXPENSE')

    ctx['income'] = income
    ctx['expense'] = expense
    ctx['net_total'] = (income['totals'].get('total') or 0) - (expense['totals'].get('total') or 0)
    return ctx


# ------------------------------------------------------------
# 4. ON-SCREEN VIEW
# ------------------------------------------------------------
class CashbookAnalysisView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/cashbook_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update(resolve_cashbook_report(self.request))
        ctx['quarters'] = QUARTERS
        ctx['month_choices'] = MONTHS
        return ctx


# ------------------------------------------------------------
# 5. EXCEL EXPORT  -> two sheets (Mapato, Matumizi) in one file,
#    same look as the other Excel exports.
# ------------------------------------------------------------
class ExportCashbookExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):

    def _period_label(self, ctx):
        if ctx['period'] == 'month':
            return ctx['months'][0][1]
        if ctx['period'] == 'quarter':
            return ctx['quarter_meta']['label']
        return f"{ctx['months'][0][1]} - {ctx['months'][-1][1]}"

    def _write_section(self, ws, ctx, section_key, title):
        month_headers = [label for _, label in ctx['months']]
        if ctx['period'] == 'quarter':
            trailing_headers = [f"JUMLA {label}" for _, label in ctx['quarter_columns']]
            trailing_headers.append(ctx['quarter_meta']['cumulative_label'])
            trailing_keys = [key for key, _ in ctx['quarter_columns']] + ['cumulative_total']
        else:
            trailing_headers = ['JUMLA']
            trailing_keys = ['total']

        headers = ['KIFUNGU'] + month_headers + trailing_headers
        total_cols = len(headers)

        title_rows = self.write_title_block(
            ws, ['PAROKIA YA EPIFANIA', title, f"MWAKA {ctx['year']} - {self._period_label(ctx)}"],
            total_cols,
        )
        header_row = title_rows + 1
        self.write_header_row(ws, header_row, headers)

        month_keys = [key for key, _ in ctx['months']]
        row_idx = header_row + 1
        for row in ctx[section_key]['rows']:
            self.write_data_cell(ws, row_idx, 1, row.get('category__name'))
            col = 2
            for key in month_keys:
                self.write_data_cell(ws, row_idx, col, float(row.get(key) or 0), number=True)
                col += 1
            for key in trailing_keys:
                self.write_data_cell(ws, row_idx, col, float(row.get(key) or 0), number=True, bold=True)
                col += 1
            row_idx += 1

        totals = ctx[section_key]['totals']
        self.write_data_cell(ws, row_idx, 1, 'JUMLA KUU', bold=True)
        col = 2
        for key in month_keys + trailing_keys:
            self.write_data_cell(ws, row_idx, col, float(totals.get(key) or 0), number=True, bold=True)
            col += 1

        self.autosize(ws, total_cols, name_col=1, name_width=28)

    def get(self, request):
        ctx = resolve_cashbook_report(request)

        wb = Workbook()
        ws1 = wb.active
        ws1.title = 'Mapato'
        self._write_section(ws1, ctx, 'income', 'MAPATO')

        ws2 = wb.create_sheet('Matumizi')
        self._write_section(ws2, ctx, 'expense', 'MATUMIZI')

        filename = f"mapato_na_matumizi_{ctx['year']}_{ctx['period']}.xlsx"
        return self.finalize(wb, filename)


# ------------------------------------------------------------
# 6. PDF EXPORT -> ?report_type=mapato | matumizi | both (default)
# ------------------------------------------------------------
class ExportCashbookPDFView(LoginRequiredMixin, View):
    def get(self, request):
        ctx = resolve_cashbook_report(request)
        report_type = request.GET.get('report_type', 'both')  # 'mapato' | 'matumizi' | 'both'

        ctx['show_income'] = report_type in ('mapato', 'both')
        ctx['show_expense'] = report_type in ('matumizi', 'both')
        ctx['generated_on'] = timezone.now().strftime('%d/%m/%Y %H:%M')

        label_bits = {'mapato': 'mapato', 'matumizi': 'matumizi', 'both': 'mapato_na_matumizi'}
        filename = f"{label_bits[report_type]}_{ctx['year']}_{ctx['period']}.pdf"

        return render_pdf_response('admin_panel/pdf/pdf_cashbook.html', ctx, filename)