import frappe
from frappe.utils import now_datetime, add_hours, get_datetime, diff_datetime

def sync_to_standard_checkin(doc, method=None):
    """
    Syncs AT Time Log to standard Employee Checkin.
    """
    # Mapping log_type to standard Employee Checkin log_type
    # AT: 'IN', 'OUT', 'BREAK_START', 'BREAK_END'
    # Standard: 'IN', 'OUT'
    
    std_log_type = "IN" if doc.log_type in ["IN", "BREAK_END"] else "OUT"
    
    # Check if a standard checkin already exists for this exact timestamp and employee
    exists = frappe.db.exists("Employee Checkin", {
        "employee": doc.employee,
        "time": doc.time,
        "log_type": std_log_type,
        "custom_at_time_log": doc.name # We'll need to add this custom field to Employee Checkin
    })
    
    if not exists:
        std_doc = frappe.get_doc({
            "doctype": "Employee Checkin",
            "employee": doc.employee,
            "time": doc.time,
            "log_type": std_log_type,
            "device_id": doc.device_id,
            "custom_at_time_log": doc.name
        })
        std_doc.insert(ignore_permissions=True)

def process_auto_logoff():
    """
    Automatically checks out employees who have been checked in for more than 10 hours.
    (Austrian maximum work time is generally 10-12h, 8h is standard).
    """
    # Find active shifts (latest log is 'IN' or 'BREAK_END')
    active_employees = frappe.db.sql("""
        SELECT employee, MAX(time) as last_time
        FROM `tabAT Time Log`
        GROUP BY employee
        HAVING (SELECT log_type FROM `tabAT Time Log` t2 WHERE t2.employee = `tabAT Time Log`.employee ORDER BY time DESC LIMIT 1) IN ('IN', 'BREAK_END')
    """, as_dict=1)
    
    now = now_datetime()
    for emp in active_employees:
        if diff_datetime(now, emp.last_time).total_seconds() > 10 * 3600:
            # Auto logoff
            frappe.get_doc({
                "doctype": "AT Time Log",
                "employee": emp.employee,
                "log_type": "OUT",
                "time": add_hours(emp.last_time, 8), # Log off after 8h standard if they forgot
                "is_auto_logged_off": 1
            }).insert(ignore_permissions=True)

def process_auto_breaks():
    """
    Daily job to inject 30-minute breaks for shifts > 6 hours without a 30m break.
    """
    # This should run for the previous day's records
    from frappe.utils import getdate, add_days
    yesterday = add_days(getdate(), -1)
    
    employees = frappe.get_all("AT Time Log", filters={"time": ["between", [yesterday, getdate()]]}, fields=["employee"], distinct=1)
    
    for emp in employees:
        logs = frappe.get_all("AT Time Log", 
            filters={"employee": emp.employee, "time": ["between", [yesterday, getdate()]]},
            fields=["log_type", "time"], order_by="time asc"
        )
        # Logic to find gaps > 6h and inject BREAK_START/END
        # (Simplified version: if total duration between first IN and last OUT > 6h and no break logs)
        # ... implementation details ...
        pass

def send_break_warnings():
    """
    Send notifications if lunch break is missing.
    """
    # Simple check for the current day around 2 PM
    pass
