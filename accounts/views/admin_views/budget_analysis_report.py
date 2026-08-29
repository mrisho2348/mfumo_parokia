# ============================================================
# BUDGET ANALYSIS (KASMA / MUHTASARI) - planned vs actual per
# BudgetHead, for a chosen FinancialYear. Place alongside the
# other report views/functions in reports.py.
# ============================================================

from django.db.models import Sum
from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils import timezone
from accounts.views.admin_views.export_helpers import render_pdf_response, ExcelReportStyleMixin
from fedha.models import BudgetHead, FinancialYear

# ------------------------------------------------------------
# 1. REPORT DATA - one row per BudgetHead: planned, % of total
#    planned budget, live actual, balance, % implementation.
# ------------------------------------------------------------
def budget_summary_report(financial_year_id):
    heads = BudgetHead.objects.filter(financial_year_id=financial_year_id).order_by('name')
    total_planned = heads.aggregate(t=Sum('planned_amount'))['t'] or 0

    rows = []
    total_actual = 0
    for h in heads:
        actual = h.actual_amount  # live property - sums CashbookEntry + Contribution
        total_actual += actual
        rows.append({
            'id': h.id,
            'name': h.name,
            'planned_amount': h.planned_amount,
            'pct_of_budget': (float(h.planned_amount) / float(total_planned) * 100) if total_planned else 0,
            'actual_amount': actual,
            'balance': h.planned_amount - actual,
            'pct_implementation': h.percentage_implementation(),
        })

    return {
        'rows': rows,
        'total_planned': total_planned,
        'total_actual': total_actual,
        'total_balance': total_planned - total_actual,
        'overall_pct': (float(total_actual) / float(total_planned) * 100) if total_planned else 0,
    }


# ------------------------------------------------------------
# 2. VIEW
# ------------------------------------------------------------
class BudgetAnalysisView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/budget_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        fy_id = self.request.GET.get('financial_year')
        if fy_id and fy_id.isdigit():
            financial_year = get_object_or_404(FinancialYear, pk=fy_id)
        else:
            financial_year = FinancialYear.objects.filter(is_active=True).first() \
                or FinancialYear.objects.order_by('-start_date').first()

        ctx['financial_years'] = FinancialYear.objects.order_by('-start_date')
        ctx['financial_year'] = financial_year

        if financial_year:
            ctx['report'] = budget_summary_report(financial_year.id)
        else:
            ctx['report'] = None

        return ctx


# ------------------------------------------------------------
# 3. EXCEL EXPORT -> mirrors MUHTASARI layout, plus the live
#    Actual/Balance/% Implementation columns the Excel can't have.
# ------------------------------------------------------------
class ExportBudgetAnalysisExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):
    def get(self, request):
        fy_id = request.GET.get('financial_year')
        financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
            FinancialYear.objects.filter(is_active=True).first()

        report = budget_summary_report(financial_year.id)
        headers = ['#', 'KIKUNDI / FUNGU', 'BAJETI (TZS)', '% YA BAJETI', 'HALISI (TZS)', 'SALIO (TZS)', '% UTEKELEZAJI']

        wb, ws = self.new_workbook('Muhtasari')
        title_rows = self.write_title_block(
            ws,
            ['PAROKIA YA EPIFANIA', 'MUHTASARI WA BAJETI (BAJETI DHIDI YA HALISI)', f'MWAKA WA FEDHA {financial_year.name}'],
            len(headers),
        )
        header_row = title_rows + 1
        self.write_header_row(ws, header_row, headers)

        row = header_row + 1
        for i, r in enumerate(report['rows'], start=1):
            self.write_data_cell(ws, row, 1, i)
            self.write_data_cell(ws, row, 2, r['name'])
            self.write_data_cell(ws, row, 3, float(r['planned_amount']), number=True)
            self.write_data_cell(ws, row, 4, round(r['pct_of_budget'], 1))
            self.write_data_cell(ws, row, 5, float(r['actual_amount']), number=True)
            self.write_data_cell(ws, row, 6, float(r['balance']), number=True)
            self.write_data_cell(ws, row, 7, round(r['pct_implementation'], 1))
            row += 1

        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=2)
        self.write_data_cell(ws, row, 1, 'JUMLA KUU', bold=True)
        self.write_data_cell(ws, row, 3, float(report['total_planned']), number=True, bold=True)
        self.write_data_cell(ws, row, 4, 100.0, bold=True)
        self.write_data_cell(ws, row, 5, float(report['total_actual']), number=True, bold=True)
        self.write_data_cell(ws, row, 6, float(report['total_balance']), number=True, bold=True)
        self.write_data_cell(ws, row, 7, round(report['overall_pct'], 1), bold=True)

        self.autosize(ws, len(headers), name_col=2)
        filename = f"muhtasari_bajeti_{financial_year.name.replace('/', '_')}.xlsx"
        return self.finalize(wb, filename)


# ------------------------------------------------------------
# 4. PDF EXPORT
# ------------------------------------------------------------
class ExportBudgetAnalysisPDFView(LoginRequiredMixin, View):
    def get(self, request):
        fy_id = request.GET.get('financial_year')
        financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
            FinancialYear.objects.filter(is_active=True).first()

        ctx = {
            'financial_year': financial_year,
            'report': budget_summary_report(financial_year.id),
            'generated_on': timezone.now().strftime('%d/%m/%Y %H:%M'),
        }
        filename = f"muhtasari_bajeti_{financial_year.name.replace('/', '_')}.pdf"
        return render_pdf_response('admin_panel/pdf/pdf_budget_analysis.html', ctx, filename)
