from calendar import month_name
from datetime import datetime

def get_financial_year_months(financial_year):
    """Return list of month numbers and names between start_date and end_date."""
    start = financial_year.start_date
    end = financial_year.end_date
    months = []
    current = start.replace(day=1)
    while current <= end:
        months.append((current.month, current.year, month_name[current.month]))
        # Move to next month
        if current.month == 12:
            current = current.replace(year=current.year+1, month=1)
        else:
            current = current.replace(month=current.month+1)
    return months