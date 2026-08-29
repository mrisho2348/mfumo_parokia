# ============================================================
# EXCEL + PDF EXPORTS for Member-level Baptism Levy Analysis -
# place right after MemberLevyAnalysisView in reports.py.
# ============================================================

from django.utils import timezone
from django.shortcuts import get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from accounts.views.admin_views.export_helpers import ExcelReportStyleMixin, render_pdf_response
from accounts.views.admin_views.member_levy_report import member_levy_report
from fedha.models import FinancialYear


def _resolve_export_params(request):
    fy_id = request.GET.get('financial_year')
    financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
        FinancialYear.objects.filter(is_active=True).first()
    selected_ids = request.GET.getlist('community')
    selected_ids = [int(c) for c in selected_ids if c.isdigit()]
    status = request.GET.get('status') or None
    search = request.GET.get('search') or None
    return financial_year, selected_ids, status, search


class ExportMemberLevyAnalysisExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):
    def get(self, request):
        financial_year, selected_ids, status, search = _resolve_export_params(request)

        report = member_levy_report(
            financial_year.id, community_ids=selected_ids or None,
            status=status, search=search,
        )

        headers = [
            'NA', 'JINA LA MUUMINI', 'JUMUIYA', 'NAMBA YA KADI',
            'AMEBATIZWA', 'ADA INAYOPASWA', 'ILIYOLIPWA', 'SALIO',
        ]

        wb, ws = self.new_workbook('Ada kwa Muumini')
        title_rows = self.write_title_block(
            ws, ['PAROKIA YA EPIFANIA', 'UCHAMBUZI WA ADA YA UBATIZO KWA MUUMINI',
                 f'MWAKA {report["financial_year"].name}'],
            len(headers),
        )
        header_row = title_rows + 1
        self.write_header_row(ws, header_row, headers)

        row = header_row + 1
        for i, m in enumerate(report['members'], start=1):
            col = 1
            self.write_data_cell(ws, row, col, i); col += 1
            self.write_data_cell(ws, row, col, f"{m['christian_name']} {m['family_name']}"); col += 1
            self.write_data_cell(ws, row, col, m['community_name']); col += 1
            self.write_data_cell(ws, row, col, m['card_number'] or '-'); col += 1
            self.write_data_cell(ws, row, col, 'Ndio' if m['baptized'] else 'Hapana'); col += 1
            self.write_data_cell(ws, row, col, float(m['amount_expected']), number=True); col += 1
            self.write_data_cell(ws, row, col, float(m['amount_paid']), number=True); col += 1
            self.write_data_cell(ws, row, col, float(m['balance']), number=True, bold=True); col += 1
            row += 1

        t = report['totals']
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=5)
        self.write_data_cell(ws, row, 1, 'JUMLA KUU', bold=True)
        self.write_data_cell(ws, row, 6, float(t['total_expected']), number=True, bold=True)
        self.write_data_cell(ws, row, 7, float(t['total_paid']), number=True, bold=True)
        self.write_data_cell(
            ws, row, 8, float(t['total_expected']) - float(t['total_paid']),
            number=True, bold=True,
        )

        self.autosize(ws, len(headers), name_col=2, name_width=26, other_width=14)
        filename = f"ada_kwa_muumini_{report['financial_year'].name.replace('/', '_')}.xlsx"
        return self.finalize(wb, filename)


class ExportMemberLevyAnalysisPDFView(LoginRequiredMixin, View):
    def get(self, request):
        financial_year, selected_ids, status, search = _resolve_export_params(request)

        ctx = {
            'report': member_levy_report(
                financial_year.id, community_ids=selected_ids or None,
                status=status, search=search,
            ),
            'generated_on': timezone.now().strftime('%d/%m/%Y %H:%M'),
        }
        filename = f"ada_kwa_muumini_{financial_year.name.replace('/', '_')}.pdf"
        return render_pdf_response(
            'admin_panel/pdf/pdf_member_levy_analysis.html', ctx, filename,
        )
