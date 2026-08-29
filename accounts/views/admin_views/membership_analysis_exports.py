# ============================================================
# EXCEL + PDF EXPORTS for Membership Analysis - place right
# after MembershipAnalysisView in reports.py.
# ============================================================


from django.utils import timezone
from django.shortcuts import get_object_or_404
from django.views import View

from accounts.views.admin_views.export_helpers import ExcelReportStyleMixin, render_pdf_response
from accounts.views.admin_views.membership_analysis_report import AGE_BANDS, membership_report
from fedha.models import FinancialYear
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

class ExportMembershipAnalysisExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):
    def get(self, request):
        fy_id = request.GET.get('financial_year')
        financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
            FinancialYear.objects.filter(is_active=True).first()
        selected_ids = request.GET.getlist('community')
        selected_ids = [int(c) for c in selected_ids if c.isdigit()]

        report = membership_report(financial_year.id, community_ids=selected_ids or None)
        age_bands = [label for label, _, _ in AGE_BANDS]

        headers = (
            ['NA', 'JINA LA JUMUIYA', 'ME', 'KE']
            + [b.upper() for b in age_bands]
            + ['WALIOBATIZWA', 'WASIOBATIZWA', 'KOMUNIO', 'KIPAIMARA', 'WANANDOA',
               'JUMLA WANAJUMUIYA', 'IDADI KAYA', 'KIASI/MTU', 'INAYOPASWA KULIPWA',
               'KILICHOLIPWA', 'SALIO']
        )

        wb, ws = self.new_workbook('Taarifa za Waumini')
        title_rows = self.write_title_block(
            ws, ['PAROKIA YA EPIFANIA', 'TAARIFA ZA WAUMINI', f'MWAKA {report["financial_year"].name}'],
            len(headers),
        )
        header_row = title_rows + 1
        self.write_header_row(ws, header_row, headers)

        row = header_row + 1
        for i, r in enumerate(report['rows'], start=1):
            col = 1
            self.write_data_cell(ws, row, col, i); col += 1
            self.write_data_cell(ws, row, col, r['community'].name); col += 1
            self.write_data_cell(ws, row, col, r['male'], number=True); col += 1
            self.write_data_cell(ws, row, col, r['female'], number=True); col += 1
            for b in age_bands:
                self.write_data_cell(ws, row, col, r['age_counts'][b], number=True); col += 1
            self.write_data_cell(ws, row, col, r['baptized'], number=True); col += 1
            self.write_data_cell(ws, row, col, r['not_baptized'], number=True); col += 1
            self.write_data_cell(ws, row, col, r['communion'], number=True); col += 1
            self.write_data_cell(ws, row, col, r['confirmed'], number=True); col += 1
            self.write_data_cell(ws, row, col, r['married'], number=True); col += 1
            self.write_data_cell(ws, row, col, r['total_members'], number=True); col += 1
            self.write_data_cell(ws, row, col, r['household_count'], number=True); col += 1
            self.write_data_cell(ws, row, col, float(r['levy_rate']), number=True); col += 1
            self.write_data_cell(ws, row, col, float(r['amount_expected']), number=True); col += 1
            self.write_data_cell(ws, row, col, float(r['amount_paid']), number=True); col += 1
            self.write_data_cell(ws, row, col, float(r['balance']), number=True, bold=True); col += 1
            row += 1

        t = report['totals']
        col = 1
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=2)
        self.write_data_cell(ws, row, 1, 'JUMLA KUU', bold=True); col = 3
        self.write_data_cell(ws, row, col, t['male'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['female'], number=True, bold=True); col += 1
        for b in age_bands:
            self.write_data_cell(ws, row, col, t['age_counts'][b], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['baptized'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['not_baptized'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['communion'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['confirmed'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['married'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['total_members'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, t['household_count'], number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, '', bold=True); col += 1  # KIASI/MTU - haina jumla
        self.write_data_cell(ws, row, col, float(t['amount_expected']), number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, float(t['amount_paid']), number=True, bold=True); col += 1
        self.write_data_cell(ws, row, col, float(t['balance']), number=True, bold=True)

        self.autosize(ws, len(headers), name_col=2, name_width=22, other_width=11)
        filename = f"taarifa_za_waumini_{report['financial_year'].name.replace('/', '_')}.xlsx"
        return self.finalize(wb, filename)


class ExportMembershipAnalysisPDFView(LoginRequiredMixin, View):
    def get(self, request):
        fy_id = request.GET.get('financial_year')
        financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
            FinancialYear.objects.filter(is_active=True).first()
        selected_ids = request.GET.getlist('community')
        selected_ids = [int(c) for c in selected_ids if c.isdigit()]

        ctx = {
            'report': membership_report(financial_year.id, community_ids=selected_ids or None),
            'age_bands': [label for label, _, _ in AGE_BANDS],
            'generated_on': timezone.now().strftime('%d/%m/%Y %H:%M'),
        }
        filename = f"taarifa_za_waumini_{financial_year.name.replace('/', '_')}.pdf"
        return render_pdf_response('admin_panel/pdf/pdf_membership_analysis.html', ctx, filename)
