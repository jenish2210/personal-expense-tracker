import csv
import io
from typing import List, Dict, Any

def generate_expenses_csv(expenses: List[Dict[str, Any]]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Header
    writer.writerow(["ID", "Date", "Category", "Amount", "Notes", "Receipt Name", "Receipt View Link", "Created At"])
    
    for exp in expenses:
        writer.writerow([
            str(exp.get("_id") or exp.get("id", "")),
            str(exp.get("expense_date", "")),
            str(exp.get("category", "")),
            f"{float(exp.get('amount', 0)):.2f}",
            str(exp.get("notes") or ""),
            str(exp.get("receipt_name", "")),
            str(exp.get("receipt_view_link", "")),
            str(exp.get("created_at", ""))
        ])
        
    return output.getvalue()
