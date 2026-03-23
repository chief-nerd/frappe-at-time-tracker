import frappe
from frappe import _
from frappe.utils import now_datetime

@frappe.whitelist()
def checkin(employee, log_type, device_id=None, timestamp=None):
    """
    Check-in/out API for Flutter app and Web UI.
    log_type: 'IN', 'OUT', 'BREAK_START', 'BREAK_END'
    """
    if not timestamp:
        timestamp = now_datetime()
    
    # Create AT Time Log
    doc = frappe.get_doc({
        "doctype": "AT Time Log",
        "employee": employee,
        "log_type": log_type,
        "time": timestamp,
        "device_id": device_id
    })
    doc.insert(ignore_permissions=True)
    
    return {
        "status": "success",
        "message": _("Logged {0} for {1}").format(log_type, employee),
        "name": doc.name
    }

@frappe.whitelist()
def get_weekly_summary(employee, start_date=None):
    """
    Returns a structured summary of the week for the UI.
    """
    if not start_date:
        from frappe.utils import get_first_day_of_week
        start_date = get_first_day_of_week(now_datetime().date())
    
    from frappe.utils import add_days, get_datetime
    end_date = add_days(start_date, 7)
    
    logs = frappe.get_all("AT Time Log", 
        filters={
            "employee": employee,
            "time": ["between", [start_date, end_date]]
        },
        fields=["name", "log_type", "time", "is_auto_logged_off", "is_auto_break"],
        order_by="time asc"
    )
    
    # Organize logs by day
    summary = {}
    for i in range(7):
        current_day = add_days(start_date, i)
        summary[str(current_day)] = []
        
    for log in logs:
        day_str = str(log.time.date())
        if day_str in summary:
            summary[day_str].append(log)
            
    return summary

@frappe.whitelist()
def bulk_edit_timesheet(employee, logs):
    """
    Allows bulk editing of time logs for a given week.
    logs: list of dicts with log data [{'name': '...', 'time': '...', 'log_type': '...'}]
    """
    for log_data in logs:
        if log_data.get("name"):
            doc = frappe.get_doc("AT Time Log", log_data["name"])
            doc.update(log_data)
            doc.save(ignore_permissions=True)
        else:
            doc = frappe.get_doc({
                "doctype": "AT Time Log",
                "employee": employee,
                **log_data
            })
            doc.insert(ignore_permissions=True)
    
    return {"status": "success"}
