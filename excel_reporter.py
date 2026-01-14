# excel_reporter.py
import json
import openpyxl
from openpyxl.styles import PatternFill


def load_json_file(file_path: str) -> dict:
    """Load JSON file and return as dictionary"""
    with open(file_path, 'r') as f:
        return json.load(f)


def get_comparison_result() -> dict:
    """Get comparison result by importing state_comparator module"""
    from state_comparator import compare_all
    return compare_all('pre_checks.json', 'post_checks.json')


def generate_excel_report(pre_json_path: str, post_json_path: str, comparison_result: dict):
    """Generate Excel report with pre-checks, post-checks, and comparison results"""

    # Load JSON files
    pre_data = load_json_file(pre_json_path)
    post_data = load_json_file(post_json_path)

    # Create workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "System Checks Comparison"

    # Set column headers
    ws['A1'] = 'Pre-Check Data'
    ws['B1'] = 'Post-Check Data'
    ws['C1'] = 'Comparison Result'

    # Define red fill for failed comparisons (background only, text stays black)
    red_fill = PatternFill(start_color='FF0000', end_color='FF0000', fill_type='solid')

    # Current row tracker
    current_row = 2

    # Process each command
    commands = ['whoami', 'uname', 'uptime', 'df', 'systemctl_apache2']

    for cmd in commands:
        # Write pre-check data
        ws[f'A{current_row}'] = json.dumps(pre_data[cmd], indent=2)

        # Write post-check data
        ws[f'B{current_row}'] = json.dumps(post_data[cmd], indent=2)

        # Write comparison result
        result = comparison_result.get(cmd, False)
        ws[f'C{current_row}'] = str(result)

        # Apply red BACKGROUND fill if comparison failed (text remains black)
        if not result:
            ws[f'C{current_row}'].fill = red_fill

        current_row += 1

    # Auto-adjust column widths
    ws.column_dimensions['A'].width = 50
    ws.column_dimensions['B'].width = 50
    ws.column_dimensions['C'].width = 20

    # Save workbook
    wb.save('upgrade_validation_report.xlsx')
    print("Report generated: upgrade_validation_report.xlsx")


if __name__ == "__main__":
    # Get comparison result
    comparison_result = get_comparison_result()

    # Generate report
    generate_excel_report('pre_checks.json', 'post_checks.json', comparison_result)