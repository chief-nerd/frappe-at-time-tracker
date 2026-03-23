from . import __version__ as app_version

app_name = "frappe_at_time_tracker"
app_title = "Austrian Time Tracker"
app_publisher = "Mimirio"
app_description = "Austrian-compliant time tracking for Frappe/ERPNext v15."
app_email = "dev@mimirio.com"
app_license = "mit"

# Requirements
# erpnext v15+
# hrms v15+

# API logic is handled in api.py
# Scheduler events for auto-breaks and auto-logoff
scheduler_events = {
    "all": [
        "frappe_at_time_tracker.at_time_tracker.logic.process_auto_logoff"
    ],
    "daily": [
        "frappe_at_time_tracker.at_time_tracker.logic.process_auto_breaks",
        "frappe_at_time_tracker.at_time_tracker.logic.send_break_warnings"
    ]
}

# Sync custom log to standard checkin
doc_events = {
    "AT Time Log": {
        "on_update": "frappe_at_time_tracker.at_time_tracker.logic.sync_to_standard_checkin"
    }
}
