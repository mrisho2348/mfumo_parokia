# ============================================================
# EXPORT VIEWS - Excel (openpyxl) + PDF (WeasyPrint) for each
# of the 4 additional Zaka reports. Place after the report
# functions/views already in accounts/views/admin_views/reports.py,
# and make sure export_helpers.py contents are imported above.
# ============================================================

from django.utils import timezone
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from openpyxl import Workbook

from accounts.views.admin_views.additional_zaka_reports import community_noncontrib_detail, community_noncontrib_summary, community_ranking_report, dropped_off_contributors, member_zaka_statement, top_contributors
from accounts.views.admin_views.export_helpers import ExcelReportStyleMixin, render_pdf_response
from wanajumuiya.models import Community


# ------------------------------------------------------------
# Shared param resolver for Non-Contributors (screen view already
# built this inline - factor it out so exports use the same logic)
# ------------------------------------------------------------
def resolve_noncontrib_report(request):
    year = int(request.GET.get('year', 2026))
    month = request.GET.get('month') or None
    month = int(month) if month else None
    selected_ids = request.GET.getlist('community')
    selected_ids = [int(c) for c in selected_ids if c.isdigit()]

    ctx = {'year': year, 'month': month, 'selected_communities': selected_ids}

    if len(selected_ids) == 1:
        ctx['mode'] = 'detail'
        ctx['community'] = Community.objects.get(pk=selected_ids[0])
        ctx['members'] = community_noncontrib_detail(selected_ids[0], year, month)
    else:
        ctx['mode'] = 'summary'
        ctx['rows'] = community_noncontrib_summary(year, community_ids=selected_ids or None, month=month)

    return ctx


# Update NonContributorsReportView.get_context_data to reuse it (optional
# refactor - the view already works standalone; this just avoids drift):
#
#   def get_context_data(self, **kwargs):
#       ctx = super().get_context_data(**kwargs)
#       ctx.update(resolve_noncontrib_report(self.request))
#       ctx['months_choices'] = MONTH_CHOICES
#       ctx['communities'] = Community.objects.order_by('name')
#       return ctx


# ============================================================
# 1. NON-CONTRIBUTORS - Excel + PDF
# ============================================================
class ExportNonContributorsExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):
    def get(self, request):
        ctx = resolve_noncontrib_report(request)
        wb, ws = self.new_workbook('Wasiochangia')

        if ctx['mode'] == 'detail':
            headers = ['NA', 'NAMBA KADI', 'JINA', 'SIMU']
            title = f"WASIOCHANGIA - {ctx['community'].name.upper()}"
        else:
            headers = ['JUMUIYA', 'WANACHAMA', 'WALIOCHANGIA', 'HAWAJACHANGIA', '% HAWAJACHANGIA']
            title = 'MUHTASARI WA WASIOCHANGIA - JUMUIYA ZOTE'

        subtitle = f"MWAKA {ctx['year']}" + (f" - MWEZI {ctx['month']}" if ctx['month'] else '')
        title_rows = self.write_title_block(ws, ['PAROKIA YA EPIFANIA', title, subtitle], len(headers))
        header_row = title_rows + 1
        self.write_header_row(ws, header_row, headers)

        row = header_row + 1
        if ctx['mode'] == 'detail':
            for i, m in enumerate(ctx['members'], start=1):
                self.write_data_cell(ws, row, 1, i)
                self.write_data_cell(ws, row, 2, m.card_number or '-')
                self.write_data_cell(ws, row, 3, f"{m.christian_name} {m.family_name}".strip())
                self.write_data_cell(ws, row, 4, m.phone or '-')
                row += 1
        else:
            for r in ctx['rows']:
                self.write_data_cell(ws, row, 1, r.name)
                self.write_data_cell(ws, row, 2, r.total_members, number=True)
                self.write_data_cell(ws, row, 3, r.contributors, number=True)
                self.write_data_cell(ws, row, 4, r.non_contributors, number=True)
                self.write_data_cell(ws, row, 5, round(r.non_contrib_pct, 1))
                row += 1

        self.autosize(ws, len(headers), name_col=(3 if ctx['mode'] == 'detail' else 1))
        return self.finalize(wb, f"wasiochangia_{ctx['year']}.xlsx")


class ExportNonContributorsPDFView(LoginRequiredMixin, View):
    def get(self, request):
        ctx = resolve_noncontrib_report(request)
        ctx['generated_on'] = timezone.now().strftime('%d/%m/%Y %H:%M')
        return render_pdf_response(
            'admin_panel/pdf/pdf_non_contributors.html', ctx, f"wasiochangia_{ctx['year']}.pdf"
        )


# ============================================================
# 2. COMMUNITY RANKING - Excel + PDF
# ============================================================
class ExportCommunityRankingExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):
    def get(self, request):
        year = int(request.GET.get('year', 2026))
        rows = community_ranking_report(year)
        headers = ['NAFASI', 'JUMUIYA', 'JUMLA ZAKA (TZS)', 'WANACHAMA', 'WALIOCHANGIA',
                   'WASTANI/MWANACHAMA', 'WASTANI/MCHANGIAJI']

        wb, ws = self.new_workbook('Ulinganisho')
        title_rows = self.write_title_block(
            ws, ['PAROKIA YA EPIFANIA', 'ULINGANISHO WA JUMUIYA (WASTANI KWA MWANACHAMA)', f'MWAKA {year}'],
            len(headers),
        )
        header_row = title_rows + 1
        self.write_header_row(ws, header_row, headers)

        row = header_row + 1
        for i, r in enumerate(rows, start=1):
            self.write_data_cell(ws, row, 1, i)
            self.write_data_cell(ws, row, 2, r.name)
            self.write_data_cell(ws, row, 3, float(r.total_zaka or 0), number=True)
            self.write_data_cell(ws, row, 4, r.total_members, number=True)
            self.write_data_cell(ws, row, 5, r.contributors, number=True)
            self.write_data_cell(ws, row, 6, round(r.per_capita_all, 0), number=True)
            self.write_data_cell(ws, row, 7, round(r.per_capita_contributors, 0), number=True)
            row += 1

        self.autosize(ws, len(headers), name_col=2)
        return self.finalize(wb, f'ulinganisho_jumuiya_{year}.xlsx')


class ExportCommunityRankingPDFView(LoginRequiredMixin, View):
    def get(self, request):
        year = int(request.GET.get('year', 2026))
        ctx = {
            'year': year,
            'rows': community_ranking_report(year),
            'generated_on': timezone.now().strftime('%d/%m/%Y %H:%M'),
        }
        return render_pdf_response(
            'admin_panel/pdf/pdf_community_ranking.html', ctx, f'ulinganisho_jumuiya_{year}.pdf'
        )


# ============================================================
# 3. LEADERBOARD - Excel + PDF
# ============================================================
class ExportLeaderboardExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):
    def get(self, request):
        year = int(request.GET.get('year', 2026))
        community_id = request.GET.get('community')
        community_id = int(community_id) if community_id and community_id.isdigit() else None
        limit = int(request.GET.get('limit', 20))

        top = top_contributors(year, limit=limit, community_id=community_id)
        dropped = dropped_off_contributors(year)

        wb = Workbook()
        ws1 = wb.active
        ws1.title = 'Top Wachangiaji'
        title_rows = self.write_title_block(
            ws1, ['PAROKIA YA EPIFANIA', 'TOP WACHANGIAJI', f'MWAKA {year}'], 4
        )
        header_row = title_rows + 1
        self.write_header_row(ws1, header_row, ['NAFASI', 'JINA', 'JUMUIYA', 'JUMLA (TZS)'])
        row = header_row + 1
        for i, m in enumerate(top, start=1):
            self.write_data_cell(ws1, row, 1, i)
            self.write_data_cell(ws1, row, 2, f"{m.christian_name} {m.family_name}".strip())
            self.write_data_cell(ws1, row, 3, m.household.community.name if m.household.community else '-')
            self.write_data_cell(ws1, row, 4, float(m.zaka_total or 0), number=True, bold=True)
            row += 1
        self.autosize(ws1, 4, name_col=2)

        ws2 = wb.create_sheet('Waliosimama')
        title_rows2 = self.write_title_block(
            ws2, ['PAROKIA YA EPIFANIA', 'WALIOSIMAMA KUCHANGA (JAN-JUN vs JUL-DEC)', f'MWAKA {year}'], 4
        )
        header_row2 = title_rows2 + 1
        self.write_header_row(ws2, header_row2, ['JINA', 'JUMUIYA', 'JAN-JUN (TZS)', 'JUL-DEC (TZS)'])
        row = header_row2 + 1
        for m in dropped:
            self.write_data_cell(ws2, row, 1, f"{m.christian_name} {m.family_name}".strip())
            self.write_data_cell(ws2, row, 2, m.household.community.name if m.household.community else '-')
            self.write_data_cell(ws2, row, 3, float(m.h1_total or 0), number=True)
            self.write_data_cell(ws2, row, 4, float(m.h2_total or 0), number=True)
            row += 1
        self.autosize(ws2, 4, name_col=1)

        return self.finalize(wb, f'wachangiaji_bora_{year}.xlsx')


class ExportLeaderboardPDFView(LoginRequiredMixin, View):
    def get(self, request):
        year = int(request.GET.get('year', 2026))
        community_id = request.GET.get('community')
        community_id = int(community_id) if community_id and community_id.isdigit() else None
        limit = int(request.GET.get('limit', 20))

        ctx = {
            'year': year,
            'top_contributors': top_contributors(year, limit=limit, community_id=community_id),
            'dropped_off': dropped_off_contributors(year),
            'generated_on': timezone.now().strftime('%d/%m/%Y %H:%M'),
        }
        return render_pdf_response('admin_panel/pdf/pdf_leaderboard.html', ctx, f'wachangiaji_bora_{year}.pdf')


# ============================================================
# 4. MEMBER PERSONAL STATEMENT - Excel + PDF
# ============================================================
class ExportMemberStatementExcelView(LoginRequiredMixin, ExcelReportStyleMixin, View):
    def get(self, request):
        member_id = int(request.GET.get('member'))
        year = int(request.GET.get('year', 2026))
        statement = member_zaka_statement(member_id, year)
        member = statement['member']

        wb, ws = self.new_workbook('Taarifa ya Zaka')
        headers = ['NA', 'TAREHE', 'KIASI (TZS)', 'NAMBA YA RISITI']
        title_rows = self.write_title_block(
            ws,
            ['PAROKIA YA EPIFANIA',
             f"TAARIFA YA ZAKA - {member.christian_name.upper()} {member.family_name.upper()}",
             f"MWAKA {year}"],
            len(headers),
        )
        header_row = title_rows + 1
        self.write_header_row(ws, header_row, headers)

        row = header_row + 1
        for i, c in enumerate(statement['contributions'], start=1):
            self.write_data_cell(ws, row, 1, i)
            self.write_data_cell(ws, row, 2, c.date.strftime('%Y-%m-%d'))
            self.write_data_cell(ws, row, 3, float(c.amount), number=True)
            self.write_data_cell(ws, row, 4, c.receipt_number or '-')
            row += 1

        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=2)
        self.write_data_cell(ws, row, 1, 'JUMLA', bold=True)
        self.write_data_cell(ws, row, 3, float(statement['total']), number=True, bold=True)

        self.autosize(ws, len(headers), name_col=2)
        return self.finalize(wb, f"taarifa_zaka_{member.christian_name}_{year}.xlsx")


class ExportMemberStatementPDFView(LoginRequiredMixin, View):
    def get(self, request):
        member_id = int(request.GET.get('member'))
        year = int(request.GET.get('year', 2026))
        statement = member_zaka_statement(member_id, year)
        ctx = {'year': year, 'statement': statement}
        filename = f"taarifa_zaka_{statement['member'].christian_name}_{year}.pdf"
        return render_pdf_response('admin_panel/pdf/pdf_member_statement.html', ctx, filename)
