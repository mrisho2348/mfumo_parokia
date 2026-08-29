# ============================================================
# SHARED EXPORT HELPERS - place near the top of
# accounts/views/admin_views/reports.py, alongside your other imports
# ============================================================

from io import BytesIO
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


def render_pdf_response(template_name, context, filename):
    """
    Renders a standalone (non-base.html) template to PDF via WeasyPrint
    and returns it as a downloadable HttpResponse.
    """
    html_string = render_to_string(template_name, context)
    pdf_bytes = HTML(string=html_string).write_pdf()

    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response


class ExcelReportStyleMixin:
    """Shared look for every openpyxl export - matches TAARIFA_ZA_MAKUSANYO_YA_ZAKA.xlsx."""

    TITLE_FILL = PatternFill('solid', fgColor='FFC000')
    HEADER_FILL = PatternFill('solid', fgColor='4472C4')
    TOTAL_FILL = PatternFill('solid', fgColor='D9E1F2')
    THIN_BORDER = Border(*(Side(style='thin', color='B7B7B7'),) * 4)
    HEADER_FONT = Font(name='Times New Roman', bold=True, color='FFFFFF')
    TITLE_FONT = Font(name='Times New Roman', bold=True, size=13)
    BODY_FONT = Font(name='Times New Roman')
    TOTAL_FONT = Font(name='Times New Roman', bold=True)
    NUMBER_FORMAT = '#,##0'

    def new_workbook(self, sheet_title):
        wb = Workbook()
        ws = wb.active
        ws.title = sheet_title
        return wb, ws

    def write_title_block(self, ws, lines, total_cols):
        for row_idx, text in enumerate(lines, start=1):
            ws.merge_cells(start_row=row_idx, start_column=1, end_row=row_idx, end_column=total_cols)
            cell = ws.cell(row=row_idx, column=1, value=text)
            cell.font = self.TITLE_FONT
            cell.fill = self.TITLE_FILL
            cell.alignment = Alignment(horizontal='center', vertical='center')
        return len(lines)  # number of rows used, so caller knows where the header row starts

    def write_header_row(self, ws, row_idx, headers):
        for col_idx, header in enumerate(headers, start=1):
            cell = ws.cell(row=row_idx, column=col_idx, value=header)
            cell.font = self.HEADER_FONT
            cell.fill = self.HEADER_FILL
            cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
            cell.border = self.THIN_BORDER

    def write_data_cell(self, ws, row, col, value, number=False, bold=False):
        cell = ws.cell(row=row, column=col, value=value)
        cell.font = self.TOTAL_FONT if bold else self.BODY_FONT
        cell.border = self.THIN_BORDER
        if number:
            cell.number_format = self.NUMBER_FORMAT
        return cell

    def autosize(self, ws, total_cols, name_col=2, name_width=30, other_width=16, label_col_width=6):
        ws.column_dimensions[get_column_letter(1)].width = label_col_width
        ws.column_dimensions[get_column_letter(name_col)].width = name_width
        for c in range(name_col + 1, total_cols + 1):
            ws.column_dimensions[get_column_letter(c)].width = other_width

    def finalize(self, wb, filename):
        buffer = BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        response = HttpResponse(
            buffer.read(),
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        return response
