from django.http import HttpResponse, JsonResponse
from django.views.generic import TemplateView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from django.db.models import Q, Prefetch, Sum, F
from accounts.decorators import role_required
from accounts.forms.utils.report_utils import get_financial_year_months
from fedha.models import BudgetHead, Contribution, FinancialYear
from liturujia.models import Sacrament
from mali.models import AssetCategory, AssetItem
from wanajumuiya.models import Community, Member, Zone
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from django.shortcuts import get_object_or_404
from matukio.models import Event
from django.utils import timezone


# ══════════════════════════════════════════════════════════════════════════════
#  SHARED PREMIUM EXCEL DESIGN SYSTEM
#  All export views use this single helper to ensure a consistent, branded look.
# ══════════════════════════════════════════════════════════════════════════════

PARISH_NAME = "PAROKIA YA EPIFANIA"

# ── Brand palette ─────────────────────────────────────────────────────────────
C_NAVY        = "0D1B2A"   # deepest header band
C_INDIGO      = "1B3A6B"   # section sub-header
C_ROYAL       = "2255C4"   # column header fill
C_SKY         = "5B9BD5"   # accent stripe / totals
C_GOLD        = "C9A84C"   # divider / highlights
C_SUCCESS_BG  = "E6F4EA"   # Ndiyo / positive cell bg
C_SUCCESS_FG  = "1A7F3C"   # Ndiyo / positive text
C_DANGER_BG   = "FDE8E8"   # Hapana / negative cell bg
C_DANGER_FG   = "9E1B1B"   # Hapana / negative text
C_WARNING_BG  = "FFF8E1"   # over-budget / warning bg
C_WARNING_FG  = "7B4F00"   # over-budget / warning text
C_ROW_ALT     = "F4F6FA"   # alternating row bg
C_WHITE       = "FFFFFF"
C_DARK        = "1A1A2E"
C_MID         = "3D3D5C"
C_SOFT        = "6B7280"
C_SUMMARY_BG  = "EEF2FF"
C_LIGHT_GRAY  = "F9FAFB"
C_TOTAL_BG    = "DDE3F0"


def _solid(hex_color: str) -> PatternFill:
    return PatternFill("solid", start_color=hex_color, end_color=hex_color)


def _border(style: str = "thin", color: str = "D0D5DD") -> Border:
    s = Side(style=style, color=color)
    return Border(left=s, right=s, top=s, bottom=s)


def _left_border(outer: str = "medium", inner: str = "thin",
                 outer_color: str = C_SKY, inner_color: str = "D0D5DD") -> Border:
    """Left accent stripe used on every data row."""
    return Border(
        left=Side(style=outer, color=outer_color),
        right=Side(style=inner, color=inner_color),
        top=Side(style=inner, color=inner_color),
        bottom=Side(style=inner, color=inner_color),
    )


def _center(wrap: bool = False) -> Alignment:
    return Alignment(horizontal="center", vertical="center", wrap_text=wrap)


def _left() -> Alignment:
    return Alignment(horizontal="left", vertical="center", indent=1)


def _right() -> Alignment:
    return Alignment(horizontal="right", vertical="center", indent=1)


class ExcelReportBuilder:
    """
    Reusable builder that stamps a consistent premium header block onto any
    worksheet and exposes helper methods for styled data rows and summary
    sections.

    Header layout (rows 1-5):
      Row 1  – Navy band  :  PARISH_NAME  (bold 20pt, gold text)
      Row 2  – Indigo band:  report_title (bold 13pt, white text)
      Row 3  – Dark band  :  Generation timestamp (italic 9pt, white)
      Row 4  – Gold band  :  Filter / info text   (italic 9pt, gold)
      Row 5  – Gold line  :  1-px solid gold divider
      Row 6  – Royal band :  Column headers       (bold 9pt, white)
      Row 7+ – Data rows
    """

    HEADER_ROWS = 6   # rows consumed by the header block (data starts at row 7)

    def __init__(self, ws, num_cols: int, report_title: str,
                 filter_text: str = "", tab_color: str = C_GOLD):
        self.ws = ws
        self.num_cols = num_cols
        self.last_col = get_column_letter(num_cols)
        self.report_title = report_title
        self.filter_text = filter_text
        self._stamp_header()
        ws.sheet_properties.tabColor = tab_color

    # ── public interface ──────────────────────────────────────────────────────

    def write_col_headers(self, headers: list):
        """Write styled column-header row (row 6)."""
        hdr_border = Border(
            left=Side(style="thin", color=C_WHITE),
            right=Side(style="thin", color=C_WHITE),
            top=Side(style="thin", color=C_WHITE),
            bottom=Side(style="medium", color=C_GOLD),
        )
        for c, h in enumerate(headers, 1):
            cell = self.ws.cell(row=6, column=c, value=h.upper())
            cell.font = Font(name="Calibri", bold=True, size=9, color=C_WHITE)
            cell.fill = _solid(C_ROYAL)
            cell.alignment = _center(wrap=True)
            cell.border = hdr_border
        self.ws.row_dimensions[6].height = 32

    def write_data_row(self, row: int, values: list,
                       bool_cols: set = None,
                       number_cols: set = None,
                       center_cols: set = None):
        """
        Write a data row with alternating background.

        bool_cols   – 1-indexed columns whose value is 'Ndiyo'/'Hapana' /
                      'Yes'/'No' → green/red badge styling
        number_cols – 1-indexed columns to right-align
        center_cols – 1-indexed columns to centre-align
        """
        bool_cols   = bool_cols   or set()
        number_cols = number_cols or set()
        center_cols = center_cols or set()

        row_bg = C_ROW_ALT if (row - self.HEADER_ROWS) % 2 == 1 else C_WHITE

        for c, value in enumerate(values, 1):
            cell = self.ws.cell(row=row, column=c, value=value)
            cell.font = Font(name="Calibri", size=9, color=C_DARK)

            # left accent stripe on first column
            cell.border = _left_border() if c == 1 else _border()

            if c in bool_cols:
                is_positive = str(value).strip() in ("Ndiyo", "Yes", "TRUE", "True")
                cell.font = Font(name="Calibri", bold=is_positive, size=9,
                                 color=C_SUCCESS_FG if is_positive else C_DANGER_FG)
                cell.fill = _solid(C_SUCCESS_BG if is_positive else C_DANGER_BG)
                cell.alignment = _center()
            elif c in number_cols:
                cell.alignment = _right()
                cell.fill = _solid(row_bg)
            elif c in center_cols:
                cell.alignment = _center()
                cell.fill = _solid(row_bg)
            else:
                cell.alignment = _left()
                cell.fill = _solid(row_bg)

        self.ws.row_dimensions[row].height = 18

    def write_total_row(self, row: int, label: str, values: list,
                        label_col_span: int = 1):
        """Write a bold totals / JUMLA row."""
        if label_col_span > 1:
            self.ws.merge_cells(
                start_row=row, start_column=1,
                end_row=row, end_column=label_col_span
            )
        lbl = self.ws.cell(row=row, column=1, value=label)
        lbl.font = Font(name="Calibri", bold=True, size=9, color=C_WHITE)
        lbl.fill = _solid(C_INDIGO)
        lbl.alignment = _left()
        lbl.border = _border(color="AABBD6")

        for c, value in enumerate(values, label_col_span + 1):
            cell = self.ws.cell(row=row, column=c, value=value)
            cell.font = Font(name="Calibri", bold=True, size=9, color=C_WHITE)
            cell.fill = _solid(C_INDIGO)
            cell.alignment = _right()
            cell.border = _border(color="AABBD6")

        self.ws.row_dimensions[row].height = 20

    def write_summary_block(self, start_row: int, title: str,
                            stats: list, value_col: int = 4):
        """
        Write a styled summary block.

        stats – list of (label, value, [optional colour override]) tuples
        value_col – column index for the numeric value cell
        """
        # spacer
        self.ws.row_dimensions[start_row].height = 6

        # header bar
        hdr_row = start_row + 1
        self.ws.merge_cells(
            f"A{hdr_row}:{get_column_letter(value_col + 1)}{hdr_row}"
        )
        hdr = self.ws.cell(row=hdr_row, column=1,
                           value=f"📊  {title}")
        hdr.font = Font(name="Calibri", bold=True, size=11, color=C_WHITE)
        hdr.fill = _solid(C_INDIGO)
        hdr.alignment = _center()
        self.ws.row_dimensions[hdr_row].height = 26

        for i, stat in enumerate(stats):
            label = stat[0]
            value = stat[1]
            fg_color = stat[2] if len(stat) > 2 else C_INDIGO
            r = hdr_row + 1 + i
            row_bg = C_ROW_ALT if i % 2 == 0 else C_WHITE

            # label spans cols 1 to value_col-1
            self.ws.merge_cells(
                f"A{r}:{get_column_letter(value_col - 1)}{r}"
            )
            lbl = self.ws.cell(row=r, column=1, value=f"  {label}")
            lbl.font = Font(name="Calibri", size=10, color=C_MID)
            lbl.fill = _solid(row_bg)
            lbl.alignment = _left()
            lbl.border = _border()
            for c in range(2, value_col):
                self.ws.cell(row=r, column=c).fill = _solid(row_bg)
                self.ws.cell(row=r, column=c).border = _border()

            val_cell = self.ws.cell(row=r, column=value_col, value=value)
            val_cell.font = Font(name="Calibri", bold=True, size=12, color=fg_color)
            val_cell.fill = _solid(C_SUMMARY_BG)
            val_cell.alignment = _center()
            val_cell.border = _border(style="medium", color="AABBD6")

            self.ws.row_dimensions[r].height = 20

        return hdr_row + 1 + len(stats)   # next available row

    def write_footer(self, row: int):
        self.ws.merge_cells(f"A{row}:{self.last_col}{row}")
        ft = self.ws.cell(row=row, column=1,
                          value="Hati hii ni ya ndani tu  •  Confidential — For internal use only"
                                f"  •  {PARISH_NAME}")
        ft.font = Font(name="Calibri", italic=True, size=8, color=C_SOFT)
        ft.alignment = _center()
        ft.fill = _solid(C_LIGHT_GRAY)
        ft.border = Border(top=Side(style="thin", color=C_GOLD))
        self.ws.row_dimensions[row].height = 14

    def freeze(self):
        """Freeze panes below the header block."""
        self.ws.freeze_panes = "A7"

    def set_col_widths(self, widths: list):
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w

    # ── private ───────────────────────────────────────────────────────────────

    def _stamp_header(self):
        ws = self.ws
        lc = self.last_col

        # Row heights
        ws.row_dimensions[1].height = 46
        ws.row_dimensions[2].height = 26
        ws.row_dimensions[3].height = 16
        ws.row_dimensions[4].height = 18
        ws.row_dimensions[5].height = 5

        # Row 1 – Parish name (navy + gold text)
        ws.merge_cells(f"A1:{lc}1")
        r1 = ws.cell(row=1, column=1, value=f"✦  {PARISH_NAME}  ✦")
        r1.font = Font(name="Calibri", bold=True, size=20, color=C_GOLD)
        r1.fill = _solid(C_NAVY)
        r1.alignment = _center()

        # Row 2 – Report title (indigo + white text)
        ws.merge_cells(f"A2:{lc}2")
        r2 = ws.cell(row=2, column=1, value=self.report_title)
        r2.font = Font(name="Calibri", bold=True, size=13, color=C_WHITE)
        r2.fill = _solid(C_INDIGO)
        r2.alignment = _center()

        # Row 3 – Generation timestamp
        ws.merge_cells(f"A3:{lc}3")
        r3 = ws.cell(row=3, column=1,
                     value=f"Imetolewa / Generated: "
                           f"{timezone.now().strftime('%d %B %Y  %H:%M')}")
        r3.font = Font(name="Calibri", italic=True, size=9, color=C_WHITE)
        r3.fill = _solid("1E2D45")
        r3.alignment = _center()

        # Row 4 – Filter / info text
        ws.merge_cells(f"A4:{lc}4")
        r4 = ws.cell(row=4, column=1,
                     value=self.filter_text or "Hakuna vichujio vilivyochaguliwa")
        r4.font = Font(name="Calibri", italic=True, size=9, color=C_GOLD)
        r4.fill = _solid("162236")
        r4.alignment = _center()

        # Row 5 – Gold divider
        ws.merge_cells(f"A5:{lc}5")
        ws["A5"].fill = _solid(C_GOLD)


def _excel_response(wb: Workbook, filename: str) -> HttpResponse:
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    wb.save(response)
    return response


# ══════════════════════════════════════════════════════════════════════════════
#  TEMPLATE VIEWS  (unchanged logic, unmodified)
# ══════════════════════════════════════════════════════════════════════════════

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ReportIndexView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/index.html'


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ContributionReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/contribution_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        start_date  = self.request.GET.get('start_date')
        end_date    = self.request.GET.get('end_date')
        member_id   = self.request.GET.get('member')
        contrib_type = self.request.GET.get('type')

        contributions = Contribution.objects.select_related(
            'member__household__community__zone'
        )
        if start_date:
            contributions = contributions.filter(date__gte=start_date)
        if end_date:
            contributions = contributions.filter(date__lte=end_date)
        if member_id:
            contributions = contributions.filter(member_id=member_id)
        if contrib_type:
            contributions = contributions.filter(contribution_type=contrib_type)

        ctx['contributions']       = contributions
        ctx['members']             = Member.objects.order_by('christian_name')
        ctx['contribution_types']  = Contribution.CONTRIBUTION_TYPES
        ctx['total_amount']        = contributions.aggregate(total=Sum('amount'))['total'] or 0
        ctx['total_count']         = contributions.count()
        ctx['start_date']          = start_date
        ctx['end_date']            = end_date
        ctx['selected_member']     = member_id
        ctx['selected_type']       = contrib_type
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class MemberContributionMatrixView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/member_contribution_matrix.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        zone_id      = self.request.GET.get('zone')
        community_id = self.request.GET.get('community')
        year_id      = self.request.GET.get('financial_year')

        ctx['zones']           = Zone.objects.order_by('name')
        ctx['financial_years'] = FinancialYear.objects.order_by('-start_date')

        if zone_id and year_id:
            zone             = get_object_or_404(Zone, pk=zone_id)
            financial_year   = get_object_or_404(FinancialYear, pk=year_id)
            ctx['selected_zone'] = zone
            ctx['selected_year'] = financial_year

            communities = Community.objects.filter(zone=zone)
            if community_id:
                communities = communities.filter(pk=community_id)
                ctx['selected_community']   = communities.first()
                ctx['show_all_communities'] = False
            else:
                ctx['show_all_communities'] = True

            ctx['communities'] = communities

            if community_id and not ctx['show_all_communities']:
                community = communities.first()
                months    = get_financial_year_months(financial_year)
                members   = Member.objects.filter(
                    household__community=community
                ).prefetch_related(
                    Prefetch(
                        'contribution_set',
                        queryset=Contribution.objects.filter(
                            date__range=(financial_year.start_date,
                                         financial_year.end_date)
                        ),
                        to_attr='year_contributions'
                    )
                ).order_by('christian_name')

                matrix     = []
                col_totals = [0] * len(months)
                for member in members:
                    contrib_map = {}
                    for c in member.year_contributions:
                        key = (c.date.month, c.date.year)
                        contrib_map[key] = contrib_map.get(key, 0) + c.amount
                    amounts = []
                    for idx, (month_num, year, _) in enumerate(months):
                        amount = contrib_map.get((month_num, year), 0)
                        amounts.append(amount)
                        col_totals[idx] += amount
                    matrix.append({'member': member, 'amounts': amounts,
                                   'total': sum(amounts)})

                ctx['months']      = months
                ctx['matrix']      = matrix
                ctx['col_totals']  = col_totals
                ctx['grand_total'] = sum(col_totals)

        return ctx


def get_communities_by_zone(request):
    zone_id = request.GET.get('zone_id')
    if zone_id:
        communities = Community.objects.filter(
            zone_id=zone_id).values('id', 'name')
        return JsonResponse({'communities': list(communities)})
    return JsonResponse({'communities': []})


def get_financial_year_months(financial_year):
    from calendar import month_name as _month_name
    start   = financial_year.start_date
    end     = financial_year.end_date
    months  = []
    current = start.replace(day=1)
    while current <= end:
        months.append((current.month, current.year, _month_name[current.month]))
        if current.month == 12:
            current = current.replace(year=current.year + 1, month=1)
        else:
            current = current.replace(month=current.month + 1)
    return months


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class MembersReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/members_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        zone_id            = self.request.GET.get('zone')
        community_id       = self.request.GET.get('community')
        role               = self.request.GET.get('role')
        is_baptized        = self.request.GET.get('is_baptized')
        has_first_communion= self.request.GET.get('has_first_communion')
        is_confirmed       = self.request.GET.get('is_confirmed')
        is_married         = self.request.GET.get('is_married')
        is_apostolate_member = self.request.GET.get('is_apostolate_member')
        search             = self.request.GET.get('search', '').strip()

        members = Member.objects.select_related(
            'household__community__zone'
        ).order_by('christian_name', 'family_name')

        if zone_id:
            members = members.filter(household__community__zone_id=zone_id)
        if community_id:
            members = members.filter(household__community_id=community_id)
        if role:
            members = members.filter(role_in_household=role)
        if is_baptized not in (None, ''):
            members = members.filter(is_baptized=is_baptized.lower() == 'true')
        if has_first_communion not in (None, ''):
            members = members.filter(has_first_communion=has_first_communion.lower() == 'true')
        if is_confirmed not in (None, ''):
            members = members.filter(is_confirmed=is_confirmed.lower() == 'true')
        if is_married not in (None, ''):
            members = members.filter(is_married=is_married.lower() == 'true')
        if is_apostolate_member not in (None, ''):
            members = members.filter(is_apostolate_member=is_apostolate_member.lower() == 'true')
        if search:
            members = members.filter(
                Q(christian_name__icontains=search) |
                Q(family_name__icontains=search) |
                Q(household__head_of_household__icontains=search)
            )

        ctx['total_members']         = members.count()
        ctx['baptized_count']        = members.filter(is_baptized=True).count()
        ctx['confirmed_count']       = members.filter(is_confirmed=True).count()
        ctx['first_communion_count'] = members.filter(has_first_communion=True).count()
        ctx['married_count']         = members.filter(is_married=True).count()
        ctx['apostolate_count']      = members.filter(is_apostolate_member=True).count()
        ctx['members']               = members[:500]
        ctx['zones']                 = Zone.objects.order_by('name')
        ctx['communities']           = Community.objects.order_by('name')
        ctx['role_choices']          = Member.ROLE_IN_HOUSEHOLD_CHOICES
        ctx['selected_zone']         = zone_id
        ctx['selected_community']    = community_id
        ctx['selected_role']         = role
        ctx['selected_baptized']     = is_baptized
        ctx['selected_first_communion'] = has_first_communion
        ctx['selected_confirmed']    = is_confirmed
        ctx['selected_married']      = is_married
        ctx['selected_apostolate']   = is_apostolate_member
        ctx['search_query']          = search
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class SacramentsReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/sacraments_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        sacrament_type = self.request.GET.get('sacrament_type')
        start_date     = self.request.GET.get('start_date')
        end_date       = self.request.GET.get('end_date')
        zone_id        = self.request.GET.get('zone')
        community_id   = self.request.GET.get('community')
        member_id      = self.request.GET.get('member')
        search         = self.request.GET.get('search', '').strip()

        sacraments = Sacrament.objects.select_related(
            'member__household__community__zone'
        ).order_by('-date')

        if sacrament_type:
            sacraments = sacraments.filter(sacrament_type=sacrament_type)
        if start_date:
            sacraments = sacraments.filter(date__gte=start_date)
        if end_date:
            sacraments = sacraments.filter(date__lte=end_date)
        if zone_id:
            sacraments = sacraments.filter(
                member__household__community__zone_id=zone_id)
        if community_id:
            sacraments = sacraments.filter(
                member__household__community_id=community_id)
        if member_id:
            sacraments = sacraments.filter(member_id=member_id)
        if search:
            sacraments = sacraments.filter(
                Q(member__christian_name__icontains=search) |
                Q(member__family_name__icontains=search) |
                Q(certificate_number__icontains=search) |
                Q(minister__icontains=search)
            )

        ctx['total_records']         = sacraments.count()
        ctx['baptism_count']         = sacraments.filter(sacrament_type='BAPTISM').count()
        ctx['first_communion_count'] = sacraments.filter(sacrament_type='FIRST_COMMUNION').count()
        ctx['confirmation_count']    = sacraments.filter(sacrament_type='CONFIRMATION').count()
        ctx['marriage_count']        = sacraments.filter(sacrament_type='MARRIAGE').count()
        ctx['sacraments']            = sacraments[:500]
        ctx['sacrament_types']       = Sacrament.SACRAMENT_TYPES
        ctx['zones']                 = Zone.objects.order_by('name')
        ctx['communities']           = Community.objects.order_by('name')
        ctx['members']               = Member.objects.order_by('christian_name', 'family_name')
        ctx['selected_type']         = sacrament_type
        ctx['start_date']            = start_date
        ctx['end_date']              = end_date
        ctx['selected_zone']         = zone_id
        ctx['selected_community']    = community_id
        ctx['selected_member']       = member_id
        ctx['search_query']          = search
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class BudgetReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/budget_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        year_id = self.request.GET.get('financial_year')
        search  = self.request.GET.get('search', '').strip()

        budget_heads = BudgetHead.objects.select_related(
            'financial_year').order_by('name')
        if year_id:
            budget_heads = budget_heads.filter(financial_year_id=year_id)
        if search:
            budget_heads = budget_heads.filter(name__icontains=search)

        ctx['budget_heads']      = budget_heads
        ctx['financial_years']   = FinancialYear.objects.order_by('-start_date')
        ctx['selected_year']     = year_id
        ctx['search_query']      = search
        ctx['total_planned']     = budget_heads.aggregate(total=Sum('planned_amount'))['total'] or 0
        ctx['total_actual']      = budget_heads.aggregate(total=Sum('actual_amount'))['total'] or 0
        ctx['total_balance']     = ctx['total_planned'] - ctx['total_actual']
        ctx['overall_percentage'] = (
            ctx['total_actual'] / ctx['total_planned'] * 100
            if ctx['total_planned'] > 0 else 0
        )
        ctx['over_budget_count'] = budget_heads.filter(
            actual_amount__gt=F('planned_amount')).count()
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class EventsReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/events_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        start_date        = self.request.GET.get('start_date')
        end_date          = self.request.GET.get('end_date')
        search            = self.request.GET.get('search', '').strip()
        requires_security = self.request.GET.get('requires_security')
        police_letter_sent= self.request.GET.get('police_letter_sent')

        events = Event.objects.all().order_by('date', 'start_time')
        if start_date:
            events = events.filter(date__gte=start_date)
        if end_date:
            events = events.filter(date__lte=end_date)
        if search:
            events = events.filter(
                Q(name__icontains=search) |
                Q(location__icontains=search) |
                Q(description__icontains=search)
            )
        if requires_security not in (None, ''):
            events = events.filter(
                requires_security=requires_security.lower() == 'true')
        if police_letter_sent not in (None, ''):
            events = events.filter(
                police_letter_sent=police_letter_sent.lower() == 'true')

        ctx['total_events']          = events.count()
        ctx['events_with_security']  = events.filter(requires_security=True).count()
        ctx['letters_sent']          = events.filter(police_letter_sent=True).count()
        ctx['events']                = events
        ctx['start_date']            = start_date
        ctx['end_date']              = end_date
        ctx['search_query']          = search
        ctx['selected_security']     = requires_security
        ctx['selected_letter']       = police_letter_sent
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class AssetsReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/reports/assets_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        category_id = self.request.GET.get('category')
        condition   = self.request.GET.get('condition')
        location    = self.request.GET.get('location')
        search      = self.request.GET.get('search', '').strip()

        assets = AssetItem.objects.select_related('category').order_by(
            'category__name', 'name')
        if category_id:
            assets = assets.filter(category_id=category_id)
        if condition:
            assets = assets.filter(condition=condition)
        if location:
            assets = assets.filter(location__icontains=location)
        if search:
            assets = assets.filter(
                Q(name__icontains=search) |
                Q(remarks__icontains=search) |
                Q(location__icontains=search)
            )

        ctx['total_asset_types']   = assets.count()
        ctx['total_quantity']      = assets.aggregate(total=Sum('quantity'))['total'] or 0
        ctx['in_use_count']        = assets.filter(condition='IN_USE').count()
        ctx['needs_repair_count']  = assets.filter(condition='NEEDS_REPAIR').count()
        ctx['broken_count']        = assets.filter(condition='BROKEN').count()
        ctx['not_in_use_count']    = assets.filter(condition='NOT_IN_USE').count()
        ctx['categories']          = AssetCategory.objects.order_by('name')
        ctx['condition_choices']   = AssetItem.CONDITION_CHOICES
        ctx['locations']           = (AssetItem.objects.exclude(location='')
                                      .values_list('location', flat=True)
                                      .distinct().order_by('location'))
        ctx['assets']              = assets
        ctx['selected_category']   = category_id
        ctx['selected_condition']  = condition
        ctx['selected_location']   = location
        ctx['search_query']        = search
        return ctx


# ══════════════════════════════════════════════════════════════════════════════
#  PREMIUM EXCEL EXPORT VIEWS
# ══════════════════════════════════════════════════════════════════════════════

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ExportContributionsExcelView(LoginRequiredMixin, View):
    """Export filtered contributions to a premium branded Excel report."""

    def get(self, request):
        start_date   = request.GET.get('start_date')
        end_date     = request.GET.get('end_date')
        member_id    = request.GET.get('member')
        contrib_type = request.GET.get('type')

        contributions = Contribution.objects.select_related(
            'member__household__community__zone'
        )
        if start_date:
            contributions = contributions.filter(date__gte=start_date)
        if end_date:
            contributions = contributions.filter(date__lte=end_date)
        if member_id:
            contributions = contributions.filter(member_id=member_id)
        if contrib_type:
            contributions = contributions.filter(contribution_type=contrib_type)

        # ── build filter text ────────────────────────────────────────────────
        filters = []
        if start_date:
            filters.append(f"Kuanzia: {start_date}")
        if end_date:
            filters.append(f"Hadi: {end_date}")
        if contrib_type:
            label = dict(Contribution.CONTRIBUTION_TYPES).get(contrib_type, contrib_type)
            filters.append(f"Aina: {label}")
        filter_text = ("Vichujio / Filters:  " + "  |  ".join(filters)
                       if filters else "")

        # ── workbook ─────────────────────────────────────────────────────────
        wb = Workbook()
        ws = wb.active
        ws.title = "Makusanyo"

        headers = [
            'Jina la Mwanachama', 'Aina ya Mchango', 'Kiasi (TZS)',
            'Tarehe', 'Nambari ya Risiti', 'Maelezo'
        ]
        num_cols = len(headers)

        rpt = ExcelReportBuilder(
            ws, num_cols,
            report_title="TAARIFA ZA MAKUSANYO  /  CONTRIBUTIONS REPORT",
            filter_text=filter_text,
            tab_color="2255C4",
        )
        rpt.write_col_headers(headers)
        rpt.freeze()
        rpt.set_col_widths([32, 24, 16, 14, 22, 28])

        # ── data rows ─────────────────────────────────────────────────────────
        current_row = ExcelReportBuilder.HEADER_ROWS + 1
        total_amount = 0

        for contrib in contributions:
            name   = f"{contrib.member.christian_name} {contrib.member.family_name}".strip()
            amount = float(contrib.amount)
            total_amount += amount
            rpt.write_data_row(
                current_row,
                [
                    name,
                    contrib.get_contribution_type_display(),
                    amount,
                    contrib.date.strftime("%d/%m/%Y"),
                    contrib.receipt_number or "",
                    contrib.remarks or "",
                ],
                number_cols={3},
            )
            # currency format
            ws.cell(current_row, 3).number_format = '#,##0.00'
            current_row += 1

        # ── totals row ────────────────────────────────────────────────────────
        rpt.write_total_row(
            current_row, "JUMLA YA MAKUSANYO",
            ["", f"TZS {total_amount:,.2f}", "", "", ""],
            label_col_span=2,
        )
        current_row += 2

        # ── summary block ─────────────────────────────────────────────────────
        total_count = contributions.count()
        rpt.write_summary_block(
            current_row,
            title="MUHTASARI  /  SUMMARY",
            stats=[
                ("Jumla ya Miamala / Total Transactions", total_count,   C_INDIGO),
                ("Jumla ya Kiasi / Total Amount (TZS)",
                 f"TZS {total_amount:,.2f}",                             C_SUCCESS_FG),
            ],
            value_col=4,
        )
        current_row += 5
        rpt.write_footer(current_row)

        return _excel_response(wb, "contributions_report.xlsx")


# ─────────────────────────────────────────────────────────────────────────────

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ExportMemberContributionMatrixView(LoginRequiredMixin, View):
    """Export contribution matrix (one sheet per community) — premium design."""

    def get(self, request):
        zone_id      = request.GET.get('zone')
        community_id = request.GET.get('community')
        year_id      = request.GET.get('financial_year')

        if not zone_id or not year_id:
            return HttpResponse(
                "Vigezo vinavyohitajika havikupatikana: zone na financial_year",
                status=400
            )

        zone           = get_object_or_404(Zone, pk=zone_id)
        financial_year = get_object_or_404(FinancialYear, pk=year_id)
        months         = get_financial_year_months(financial_year)

        if community_id and community_id != 'all':
            communities = Community.objects.filter(pk=community_id, zone=zone)
        else:
            communities = Community.objects.filter(zone=zone).order_by('name')

        if not communities.exists():
            return HttpResponse(
                "Hakuna jumuiya zilizopatikana kwa vigezo vilivyochaguliwa.",
                status=404
            )

        wb = Workbook()
        wb.remove(wb.active)

        for community in communities:
            sheet_name = community.name[:31]
            ws = wb.create_sheet(title=sheet_name)

            # headers: Member Name + one col per month + Total
            col_headers = ["Jina la Mwanachama"]
            month_labels = []
            for month_num, year, month_name in months:
                label = f"{month_name[:3]} {year}"
                col_headers.append(label)
                month_labels.append((month_num, year))
            col_headers.append("Jumla (TZS)")
            num_cols = len(col_headers)

            filter_text = (
                f"Vichujio / Filters:  Kanda: {zone.name.upper()}  |  "
                f"Jumuiya: {community.name.upper()}  |  "
                f"Mwaka wa Fedha: {financial_year.name}"
            )

            rpt = ExcelReportBuilder(
                ws, num_cols,
                report_title="TAARIFA ZA MAKUSANYO YA ZAKA  /  TITHE CONTRIBUTION MATRIX",
                filter_text=filter_text,
                tab_color=C_GOLD,
            )
            rpt.write_col_headers(col_headers)
            rpt.freeze()

            # set column widths
            widths = [36] + [13] * len(month_labels) + [15]
            rpt.set_col_widths(widths)

            # ── data rows ─────────────────────────────────────────────────────
            members = Member.objects.filter(
                household__community=community
            ).prefetch_related(
                Prefetch(
                    'contribution_set',
                    queryset=Contribution.objects.filter(
                        date__range=(financial_year.start_date,
                                     financial_year.end_date)
                    ),
                    to_attr='year_contributions'
                )
            ).order_by('christian_name')

            current_row  = ExcelReportBuilder.HEADER_ROWS + 1
            data_start   = current_row
            col_totals   = [0.0] * len(month_labels)

            for member in members:
                contrib_map = {}
                for c in member.year_contributions:
                    key = (c.date.month, c.date.year)
                    contrib_map[key] = contrib_map.get(key, 0) + float(c.amount)

                row_bg = C_ROW_ALT if (current_row - data_start) % 2 == 0 else C_WHITE
                monthly_amounts = []
                member_total    = 0.0

                for i, (month_num, year) in enumerate(month_labels):
                    amt = contrib_map.get((month_num, year), 0.0)
                    monthly_amounts.append(amt)
                    col_totals[i] += amt
                    member_total  += amt

                values = [
                    f"{member.christian_name} {member.family_name}".strip(),
                    *monthly_amounts,
                    member_total,
                ]
                rpt.write_data_row(
                    current_row, values,
                    number_cols=set(range(2, num_cols + 1)),
                )
                # currency format for all numeric cells
                for c in range(2, num_cols + 1):
                    ws.cell(current_row, c).number_format = '#,##0.00'
                    ws.cell(current_row, c).fill = _solid(row_bg)

                # highlight total column distinctly
                total_cell = ws.cell(current_row, num_cols)
                total_cell.font = Font(name="Calibri", bold=True, size=9,
                                       color=C_WHITE)
                total_cell.fill = _solid(C_SKY)
                total_cell.border = _border(color="AABBD6")

                current_row += 1

            # ── JUMLA row ─────────────────────────────────────────────────────
            if members.exists():
                grand_total = sum(col_totals)
                rpt.write_total_row(
                    current_row,
                    "JUMLA KWA SAFU  /  COLUMN TOTALS",
                    [*[f"=SUM({get_column_letter(c+2)}{data_start}:"
                       f"{get_column_letter(c+2)}{current_row-1})"
                       for c in range(len(month_labels))],
                     f"=SUM({get_column_letter(num_cols)}{data_start}:"
                     f"{get_column_letter(num_cols)}{current_row-1})"],
                    label_col_span=1,
                )
                for c in range(2, num_cols + 1):
                    ws.cell(current_row, c).number_format = '#,##0.00'
                current_row += 2

                rpt.write_summary_block(
                    current_row,
                    title="MUHTASARI",
                    stats=[
                        ("Jumla ya Waumini / Total Members",
                         members.count(), C_INDIGO),
                        ("Jumla ya Miezi / Total Months",
                         len(month_labels), C_INDIGO),
                        (f"Jumla Kuu / Grand Total (TZS)",
                         f"TZS {grand_total:,.2f}", C_SUCCESS_FG),
                    ],
                    value_col=4,
                )
                current_row += 7

            rpt.write_footer(current_row)

        return _excel_response(wb, "Taarifa_za_Makusanyo_ya_Zaka.xlsx")


# ─────────────────────────────────────────────────────────────────────────────

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ExportMembersReportExcelView(LoginRequiredMixin, View):
    """Export filtered members directory — premium branded Excel."""

    def get(self, request):
        zone_id              = request.GET.get('zone')
        community_id         = request.GET.get('community')
        role                 = request.GET.get('role')
        is_baptized          = request.GET.get('is_baptized')
        has_first_communion  = request.GET.get('has_first_communion')
        is_confirmed         = request.GET.get('is_confirmed')
        is_married           = request.GET.get('is_married')
        is_apostolate_member = request.GET.get('is_apostolate_member')
        search               = request.GET.get('search', '').strip()

        members = Member.objects.select_related(
            'household__community__zone'
        ).order_by('christian_name', 'family_name')

        if zone_id:
            members = members.filter(household__community__zone_id=zone_id)
        if community_id:
            members = members.filter(household__community_id=community_id)
        if role:
            members = members.filter(role_in_household=role)
        if is_baptized not in (None, ''):
            members = members.filter(is_baptized=is_baptized.lower() == 'true')
        if has_first_communion not in (None, ''):
            members = members.filter(has_first_communion=has_first_communion.lower() == 'true')
        if is_confirmed not in (None, ''):
            members = members.filter(is_confirmed=is_confirmed.lower() == 'true')
        if is_married not in (None, ''):
            members = members.filter(is_married=is_married.lower() == 'true')
        if is_apostolate_member not in (None, ''):
            members = members.filter(is_apostolate_member=is_apostolate_member.lower() == 'true')
        if search:
            members = members.filter(
                Q(christian_name__icontains=search) |
                Q(family_name__icontains=search) |
                Q(household__head_of_household__icontains=search)
            )

        # ── filter text ───────────────────────────────────────────────────────
        filters = []
        if zone_id:
            try:
                filters.append(f"Kanda: {Zone.objects.get(pk=zone_id).name}")
            except Zone.DoesNotExist:
                pass
        if community_id:
            try:
                filters.append(
                    f"Jumuiya: {Community.objects.get(pk=community_id).name}")
            except Community.DoesNotExist:
                pass
        if role:
            label = dict(Member.ROLE_IN_HOUSEHOLD_CHOICES).get(role, role)
            filters.append(f"Nafasi: {label}")
        if search:
            filters.append(f"Utafutaji: {search}")
        if is_baptized == 'true':
            filters.append("Waliobatizwa")
        if has_first_communion == 'true':
            filters.append("Komunyo ya Kwanza")
        if is_confirmed == 'true':
            filters.append("Kipaimara")
        if is_married == 'true':
            filters.append("Waliofunga Ndoa")
        if is_apostolate_member == 'true':
            filters.append("Wanapostolato")
        filter_text = ("Vichujio / Filters:  " + "  |  ".join(filters)
                       if filters else "")

        # ── workbook ──────────────────────────────────────────────────────────
        wb = Workbook()
        ws = wb.active
        ws.title = "Waumini"

        headers = [
            'Jina la Kikristo', 'Jina la Familia', 'Jinsia',
            'Tarehe ya Kuzaliwa', 'Simu', 'Kaya', 'Jumuiya', 'Kanda',
            'Nafasi Nyumbani', 'Ubatizo', 'Komunyo ya Kwanza',
            'Kipaimara', 'Ndoa', 'Uapostolato',
        ]
        num_cols = len(headers)

        rpt = ExcelReportBuilder(
            ws, num_cols,
            report_title="TAARIFA ZA WAUMINI  /  PARISH MEMBERS DIRECTORY",
            filter_text=filter_text,
            tab_color=C_GOLD,
        )
        rpt.write_col_headers(headers)
        rpt.freeze()
        rpt.set_col_widths([16, 16, 9, 16, 14, 20, 16, 14, 16, 10, 14, 12, 9, 14])

        # ── data rows ─────────────────────────────────────────────────────────
        BOOL_COLS = {10, 11, 12, 13, 14}
        current_row = ExcelReportBuilder.HEADER_ROWS + 1

        for member in members:
            rpt.write_data_row(
                current_row,
                [
                    member.christian_name,
                    member.family_name,
                    member.get_gender_display(),
                    member.date_of_birth.strftime('%d/%m/%Y') if member.date_of_birth else '',
                    member.phone or '',
                    member.household.head_of_household if member.household else '',
                    (member.household.community.name
                     if member.household and member.household.community else ''),
                    (member.household.community.zone.name
                     if member.household and member.household.community
                     and member.household.community.zone else ''),
                    member.get_role_in_household_display(),
                    'Ndiyo' if member.is_baptized else 'Hapana',
                    'Ndiyo' if member.has_first_communion else 'Hapana',
                    'Ndiyo' if member.is_confirmed else 'Hapana',
                    'Ndiyo' if member.is_married else 'Hapana',
                    'Ndiyo' if member.is_apostolate_member else 'Hapana',
                ],
                bool_cols=BOOL_COLS,
                center_cols={3},
            )
            current_row += 1

        current_row += 1

        # ── summary block ─────────────────────────────────────────────────────
        total   = members.count()
        baptized = members.filter(is_baptized=True).count()
        confirmed= members.filter(is_confirmed=True).count()
        communed = members.filter(has_first_communion=True).count()
        married  = members.filter(is_married=True).count()
        apostolate = members.filter(is_apostolate_member=True).count()

        next_row = rpt.write_summary_block(
            current_row,
            title="MUHTASARI  /  SUMMARY",
            stats=[
                ("Jumla ya Waumini / Total Members",          total,      C_INDIGO),
                ("Waliobatizwa / Baptized",                   baptized,   C_SUCCESS_FG),
                ("Komunyo ya Kwanza / First Communion",       communed,   C_SUCCESS_FG),
                ("Waliopewa Kipaimara / Confirmed",           confirmed,  C_SUCCESS_FG),
                ("Waliofunga Ndoa / Married",                 married,    C_SUCCESS_FG),
                ("Wanapostolato / Apostolate Members",        apostolate, C_SUCCESS_FG),
            ],
            value_col=4,
        )
        rpt.write_footer(next_row + 1)

        return _excel_response(wb, "members_report.xlsx")


# ─────────────────────────────────────────────────────────────────────────────

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ExportSacramentsReportExcelView(LoginRequiredMixin, View):
    """Export filtered sacraments to a premium branded Excel report."""

    def get(self, request):
        sacrament_type = request.GET.get('sacrament_type')
        start_date     = request.GET.get('start_date')
        end_date       = request.GET.get('end_date')
        zone_id        = request.GET.get('zone')
        community_id   = request.GET.get('community')
        member_id      = request.GET.get('member')
        search         = request.GET.get('search', '').strip()

        sacraments = Sacrament.objects.select_related(
            'member__household__community__zone'
        ).order_by('-date')

        if sacrament_type:
            sacraments = sacraments.filter(sacrament_type=sacrament_type)
        if start_date:
            sacraments = sacraments.filter(date__gte=start_date)
        if end_date:
            sacraments = sacraments.filter(date__lte=end_date)
        if zone_id:
            sacraments = sacraments.filter(
                member__household__community__zone_id=zone_id)
        if community_id:
            sacraments = sacraments.filter(
                member__household__community_id=community_id)
        if member_id:
            sacraments = sacraments.filter(member_id=member_id)
        if search:
            sacraments = sacraments.filter(
                Q(member__christian_name__icontains=search) |
                Q(member__family_name__icontains=search) |
                Q(certificate_number__icontains=search) |
                Q(minister__icontains=search)
            )

        # ── filter text ───────────────────────────────────────────────────────
        filters = []
        if sacrament_type:
            label = dict(Sacrament.SACRAMENT_TYPES).get(sacrament_type, sacrament_type)
            filters.append(f"Aina: {label}")
        if start_date:
            filters.append(f"Kuanzia: {start_date}")
        if end_date:
            filters.append(f"Hadi: {end_date}")
        if search:
            filters.append(f"Utafutaji: {search}")
        filter_text = ("Vichujio / Filters:  " + "  |  ".join(filters)
                       if filters else "")

        # ── workbook ──────────────────────────────────────────────────────────
        wb = Workbook()
        ws = wb.active
        ws.title = "Sakramenti"

        headers = [
            'Jina la Mwanachama', 'Aina ya Sakramenti', 'Tarehe Iliyopokelewa',
            'Msimamizi / Minister', 'Nambari ya Cheti', 'Maelezo',
            'Jumuiya', 'Kanda',
        ]
        num_cols = len(headers)

        rpt = ExcelReportBuilder(
            ws, num_cols,
            report_title="TAARIFA ZA SAKRAMENTI  /  SACRAMENTS REPORT",
            filter_text=filter_text,
            tab_color="8B3A8B",
        )
        rpt.write_col_headers(headers)
        rpt.freeze()
        rpt.set_col_widths([28, 22, 20, 24, 20, 28, 18, 14])

        # ── data rows ─────────────────────────────────────────────────────────
        current_row = ExcelReportBuilder.HEADER_ROWS + 1

        for sac in sacraments:
            member_name = (
                f"{sac.member.christian_name} {sac.member.family_name}".strip()
            )
            community = (
                sac.member.household.community.name
                if sac.member.household and sac.member.household.community else ''
            )
            zone = (
                sac.member.household.community.zone.name
                if sac.member.household
                and sac.member.household.community
                and sac.member.household.community.zone else ''
            )
            rpt.write_data_row(
                current_row,
                [
                    member_name,
                    sac.get_sacrament_type_display(),
                    sac.date.strftime('%d/%m/%Y'),
                    sac.minister or '',
                    sac.certificate_number or '',
                    sac.remarks or '',
                    community,
                    zone,
                ],
                center_cols={3},
            )
            current_row += 1

        current_row += 1

        # ── summary block ─────────────────────────────────────────────────────
        next_row = rpt.write_summary_block(
            current_row,
            title="MUHTASARI  /  SUMMARY",
            stats=[
                ("Jumla ya Sakramenti / Total Records",
                 sacraments.count(), C_INDIGO),
                ("Ubatizo / Baptisms",
                 sacraments.filter(sacrament_type='BAPTISM').count(),          C_ROYAL),
                ("Komunyo ya Kwanza / First Communions",
                 sacraments.filter(sacrament_type='FIRST_COMMUNION').count(),  C_SUCCESS_FG),
                ("Kipaimara / Confirmations",
                 sacraments.filter(sacrament_type='CONFIRMATION').count(),     C_SUCCESS_FG),
                ("Ndoa / Marriages",
                 sacraments.filter(sacrament_type='MARRIAGE').count(),         "8B3A8B"),
            ],
            value_col=4,
        )
        rpt.write_footer(next_row + 1)

        return _excel_response(wb, "sacraments_report.xlsx")


# ─────────────────────────────────────────────────────────────────────────────

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ExportBudgetReportExcelView(LoginRequiredMixin, View):
    """Export budget vs actual to a premium branded Excel report."""

    def get(self, request):
        year_id = request.GET.get('financial_year')
        search  = request.GET.get('search', '').strip()

        budget_heads = BudgetHead.objects.select_related(
            'financial_year').order_by('name')
        if year_id:
            budget_heads = budget_heads.filter(financial_year_id=year_id)
        if search:
            budget_heads = budget_heads.filter(name__icontains=search)

        # ── filter text ───────────────────────────────────────────────────────
        filters = []
        if year_id:
            try:
                fy = FinancialYear.objects.get(pk=year_id)
                filters.append(f"Mwaka wa Fedha: {fy.name}")
            except FinancialYear.DoesNotExist:
                pass
        if search:
            filters.append(f"Utafutaji: {search}")
        filter_text = ("Vichujio / Filters:  " + "  |  ".join(filters)
                       if filters else "")

        # ── workbook ──────────────────────────────────────────────────────────
        wb = Workbook()
        ws = wb.active
        ws.title = "Bajeti"

        headers = [
            'Kichwa cha Bajeti / Budget Head', 'Mwaka wa Fedha',
            'Kiasi Kilichopangwa (TZS)', 'Kiasi Halisi (TZS)',
            'Salio / Balance (TZS)', 'Utekelezaji (%)',
        ]
        num_cols = len(headers)

        rpt = ExcelReportBuilder(
            ws, num_cols,
            report_title="TAARIFA YA BAJETI  /  BUDGET vs ACTUAL REPORT",
            filter_text=filter_text,
            tab_color="1A7F3C",
        )
        rpt.write_col_headers(headers)
        rpt.freeze()
        rpt.set_col_widths([36, 20, 22, 22, 22, 18])

        # ── data rows ─────────────────────────────────────────────────────────
        current_row = ExcelReportBuilder.HEADER_ROWS + 1

        for bh in budget_heads:
            balance    = bh.balance()
            percentage = bh.percentage_implementation()
            row_bg     = C_ROW_ALT if (current_row - ExcelReportBuilder.HEADER_ROWS) % 2 == 1 else C_WHITE

            rpt.write_data_row(
                current_row,
                [
                    bh.name,
                    bh.financial_year.name,
                    float(bh.planned_amount),
                    float(bh.actual_amount),
                    float(balance),
                    f"{percentage:.1f}%",
                ],
                number_cols={3, 4, 5},
                center_cols={6},
            )

            # currency formatting
            for c in (3, 4, 5):
                ws.cell(current_row, c).number_format = '#,##0.00'

            # ── over-budget warning on balance column ──────────────────────
            bal_cell = ws.cell(current_row, 5)
            if balance < 0:
                bal_cell.font = Font(name="Calibri", bold=True, size=9,
                                     color=C_DANGER_FG)
                bal_cell.fill = _solid(C_DANGER_BG)
            elif balance == 0:
                bal_cell.fill = _solid(C_WARNING_BG)
                bal_cell.font = Font(name="Calibri", size=9, color=C_WARNING_FG)

            # ── percentage bar-style fill ──────────────────────────────────
            pct_cell = ws.cell(current_row, 6)
            if percentage >= 100:
                pct_cell.font = Font(name="Calibri", bold=True, size=9,
                                     color=C_DANGER_FG)
                pct_cell.fill = _solid(C_DANGER_BG)
            elif percentage >= 75:
                pct_cell.font = Font(name="Calibri", size=9, color=C_WARNING_FG)
                pct_cell.fill = _solid(C_WARNING_BG)
            else:
                pct_cell.font = Font(name="Calibri", size=9, color=C_SUCCESS_FG)
                pct_cell.fill = _solid(C_SUCCESS_BG)

            current_row += 1

        # ── totals row ────────────────────────────────────────────────────────
        total_planned = budget_heads.aggregate(
            total=Sum('planned_amount'))['total'] or 0
        total_actual  = budget_heads.aggregate(
            total=Sum('actual_amount'))['total'] or 0
        total_balance = total_planned - total_actual
        overall_pct   = (total_actual / total_planned * 100
                         if total_planned > 0 else 0)

        rpt.write_total_row(
            current_row, "JUMLA  /  TOTALS",
            [
                "",
                float(total_planned),
                float(total_actual),
                float(total_balance),
                f"{overall_pct:.1f}%",
            ],
            label_col_span=2,
        )
        for c in (3, 4, 5):
            ws.cell(current_row, c).number_format = '#,##0.00'
        current_row += 2

        # ── summary block ─────────────────────────────────────────────────────
        next_row = rpt.write_summary_block(
            current_row,
            title="MUHTASARI WA BAJETI  /  BUDGET SUMMARY",
            stats=[
                ("Kiasi Kilichopangwa / Total Planned",
                 f"TZS {total_planned:,.2f}",   C_INDIGO),
                ("Kiasi Halisi / Total Actual",
                 f"TZS {total_actual:,.2f}",    C_SUCCESS_FG),
                ("Salio la Jumla / Total Balance",
                 f"TZS {total_balance:,.2f}",
                 C_SUCCESS_FG if total_balance >= 0 else C_DANGER_FG),
                ("Utekelezaji wa Jumla / Overall Implementation",
                 f"{overall_pct:.1f}%",
                 C_SUCCESS_FG if overall_pct <= 100 else C_DANGER_FG),
                ("Vichwa vya Bajeti / Budget Heads Count",
                 budget_heads.count(),           C_INDIGO),
            ],
            value_col=4,
        )
        rpt.write_footer(next_row + 1)

        return _excel_response(wb, "budget_report.xlsx")


# ─────────────────────────────────────────────────────────────────────────────

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ExportEventsReportExcelView(LoginRequiredMixin, View):
    """Export events list to a premium branded Excel report."""

    def get(self, request):
        start_date         = request.GET.get('start_date')
        end_date           = request.GET.get('end_date')
        search             = request.GET.get('search', '').strip()
        requires_security  = request.GET.get('requires_security')
        police_letter_sent = request.GET.get('police_letter_sent')

        events = Event.objects.all().order_by('date', 'start_time')

        if start_date:
            events = events.filter(date__gte=start_date)
        if end_date:
            events = events.filter(date__lte=end_date)
        if search:
            events = events.filter(
                Q(name__icontains=search) |
                Q(location__icontains=search) |
                Q(description__icontains=search)
            )
        if requires_security not in (None, ''):
            events = events.filter(
                requires_security=requires_security.lower() == 'true')
        if police_letter_sent not in (None, ''):
            events = events.filter(
                police_letter_sent=police_letter_sent.lower() == 'true')

        # ── filter text ───────────────────────────────────────────────────────
        filters = []
        if start_date:
            filters.append(f"Kuanzia: {start_date}")
        if end_date:
            filters.append(f"Hadi: {end_date}")
        if requires_security == 'true':
            filters.append("Zinahitaji Usalama")
        if police_letter_sent == 'true':
            filters.append("Barua ya Polisi Imetumwa")
        if search:
            filters.append(f"Utafutaji: {search}")
        filter_text = ("Vichujio / Filters:  " + "  |  ".join(filters)
                       if filters else "")

        # ── workbook ──────────────────────────────────────────────────────────
        wb = Workbook()
        ws = wb.active
        ws.title = "Matukio"

        headers = [
            'Jina la Tukio / Event Name', 'Tarehe', 'Muda wa Kuanza',
            'Muda wa Kuisha', 'Mahali / Location', 'Maelezo',
            'Inahitaji Usalama?', 'Barua ya Polisi?',
            'Jibu la Polisi', 'Tarehe ya Ombi',
        ]
        num_cols = len(headers)

        rpt = ExcelReportBuilder(
            ws, num_cols,
            report_title="TAARIFA ZA MATUKIO  /  EVENTS REPORT",
            filter_text=filter_text,
            tab_color="C9522C",
        )
        rpt.write_col_headers(headers)
        rpt.freeze()
        rpt.set_col_widths([30, 13, 14, 14, 22, 28, 16, 16, 20, 14])

        # ── data rows ─────────────────────────────────────────────────────────
        current_row = ExcelReportBuilder.HEADER_ROWS + 1

        for ev in events:
            rpt.write_data_row(
                current_row,
                [
                    ev.name,
                    ev.date.strftime('%d/%m/%Y'),
                    ev.start_time.strftime('%H:%M') if ev.start_time else '',
                    ev.end_time.strftime('%H:%M')   if ev.end_time   else '',
                    ev.location or '',
                    ev.description or '',
                    'Ndiyo' if ev.requires_security  else 'Hapana',
                    'Ndiyo' if ev.police_letter_sent else 'Hapana',
                    ev.police_response or '',
                    ev.request_date.strftime('%d/%m/%Y') if ev.request_date else '',
                ],
                bool_cols={7, 8},
                center_cols={2, 3, 4, 10},
            )
            current_row += 1

        current_row += 1

        # ── summary block ─────────────────────────────────────────────────────
        total_events   = events.count()
        security_count = events.filter(requires_security=True).count()
        letters_sent   = events.filter(police_letter_sent=True).count()

        next_row = rpt.write_summary_block(
            current_row,
            title="MUHTASARI WA MATUKIO  /  EVENTS SUMMARY",
            stats=[
                ("Jumla ya Matukio / Total Events",
                 total_events,    C_INDIGO),
                ("Zinahitaji Usalama / Require Security",
                 security_count,  C_WARNING_FG),
                ("Barua za Polisi Zilizotumwa / Police Letters Sent",
                 letters_sent,    C_SUCCESS_FG),
                ("Bila Barua ya Polisi / Without Police Letter",
                 total_events - letters_sent,
                 C_DANGER_FG if (total_events - letters_sent) > 0 else C_SUCCESS_FG),
            ],
            value_col=4,
        )
        rpt.write_footer(next_row + 1)

        return _excel_response(wb, "events_report.xlsx")


# ─────────────────────────────────────────────────────────────────────────────

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ExportAssetsReportExcelView(LoginRequiredMixin, View):
    """Export assets inventory to a premium branded Excel report."""

    def get(self, request):
        category_id = request.GET.get('category')
        condition   = request.GET.get('condition')
        location    = request.GET.get('location')
        search      = request.GET.get('search', '').strip()

        assets = AssetItem.objects.select_related('category').order_by(
            'category__name', 'name')
        if category_id:
            assets = assets.filter(category_id=category_id)
        if condition:
            assets = assets.filter(condition=condition)
        if location:
            assets = assets.filter(location__icontains=location)
        if search:
            assets = assets.filter(
                Q(name__icontains=search) |
                Q(remarks__icontains=search) |
                Q(location__icontains=search)
            )

        # ── filter text ───────────────────────────────────────────────────────
        filters = []
        if category_id:
            try:
                cat = AssetCategory.objects.get(pk=category_id)
                filters.append(f"Kategoria: {cat.name}")
            except AssetCategory.DoesNotExist:
                pass
        if condition:
            label = dict(AssetItem.CONDITION_CHOICES).get(condition, condition)
            filters.append(f"Hali: {label}")
        if location:
            filters.append(f"Mahali: {location}")
        if search:
            filters.append(f"Utafutaji: {search}")
        filter_text = ("Vichujio / Filters:  " + "  |  ".join(filters)
                       if filters else "")

        # ── workbook ──────────────────────────────────────────────────────────
        wb = Workbook()
        ws = wb.active
        ws.title = "Mali"

        headers = [
            'Jina la Kitu / Item Name', 'Kategoria / Category',
            'Idadi / Quantity', 'Hali / Condition',
            'Mahali / Location', 'Maelezo / Remarks', 'Tarehe ya Kuingizwa',
        ]
        num_cols = len(headers)

        rpt = ExcelReportBuilder(
            ws, num_cols,
            report_title="TAARIFA ZA MALI  /  ASSETS INVENTORY REPORT",
            filter_text=filter_text,
            tab_color="8B4513",
        )
        rpt.write_col_headers(headers)
        rpt.freeze()
        rpt.set_col_widths([30, 22, 12, 18, 22, 30, 18])

        # ── condition colour map ───────────────────────────────────────────────
        CONDITION_STYLE = {
            'IN_USE':       (C_SUCCESS_BG, C_SUCCESS_FG),
            'NEEDS_REPAIR': (C_WARNING_BG, C_WARNING_FG),
            'BROKEN':       (C_DANGER_BG,  C_DANGER_FG),
            'NOT_IN_USE':   ("F0F0F0",     "555555"),
        }

        current_row = ExcelReportBuilder.HEADER_ROWS + 1

        for asset in assets:
            rpt.write_data_row(
                current_row,
                [
                    asset.name,
                    asset.category.name,
                    asset.quantity,
                    asset.get_condition_display(),
                    asset.location or '',
                    asset.remarks or '',
                    asset.entry_date.strftime('%d/%m/%Y') if asset.entry_date else '',
                ],
                number_cols={3},
                center_cols={7},
            )

            # ── condition badge ────────────────────────────────────────────────
            cond_cell = ws.cell(current_row, 4)
            bg, fg = CONDITION_STYLE.get(asset.condition, (C_ROW_ALT, C_DARK))
            cond_cell.font = Font(name="Calibri", bold=True, size=9, color=fg)
            cond_cell.fill = _solid(bg)
            cond_cell.alignment = _center()

            current_row += 1

        current_row += 1

        # ── summary block ─────────────────────────────────────────────────────
        total_quantity   = assets.aggregate(total=Sum('quantity'))['total'] or 0
        total_items      = assets.count()
        in_use           = assets.filter(condition='IN_USE').count()
        needs_repair     = assets.filter(condition='NEEDS_REPAIR').count()
        broken           = assets.filter(condition='BROKEN').count()
        not_in_use       = assets.filter(condition='NOT_IN_USE').count()

        next_row = rpt.write_summary_block(
            current_row,
            title="MUHTASARI WA MALI  /  ASSETS SUMMARY",
            stats=[
                ("Aina za Vitu / Total Item Types",      total_items,    C_INDIGO),
                ("Jumla ya Idadi / Total Quantity",       total_quantity, C_INDIGO),
                ("Inatumika / In Use",                    in_use,         C_SUCCESS_FG),
                ("Inahitaji Matengenezo / Needs Repair",  needs_repair,   C_WARNING_FG),
                ("Imevunjika / Broken",                   broken,         C_DANGER_FG),
                ("Haitumiki / Not In Use",                not_in_use,     C_SOFT),
            ],
            value_col=4,
        )
        rpt.write_footer(next_row + 1)

        return _excel_response(wb, "assets_report.xlsx")