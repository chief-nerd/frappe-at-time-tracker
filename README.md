# Austrian Time Tracker (frappe_at_time_tracker)

Austrian-compliant time tracking for Frappe/ERPNext v15.

## Features

- **Austrian Labor Law Compliance**: Automatic breaks (30 mins after 6 hours) and auto-logoff after 8/10 hours.
- **Friendly UI**: One-click check-in/out dashboard.
- **Bulk Weekly Editing**: Easy spreadsheet-like grid for employees and managers.
- **Mobile Friendly API**: Simple endpoints for check-in/out via Flutter app.
- **ERPNext Integration**: Automatically syncs with standard `Employee Checkin` and `Attendance` records.

## Installation

```bash
bench get-app https://github.com/mimirio-com/frappe-at-time-tracker
bench --site [your-site] install-app frappe_at_time_tracker
```

## API Usage

- `frappe_at_time_tracker.api.checkin`: Punch in/out from external devices.
- `frappe_at_time_tracker.api.get_weekly_summary`: Retrieve structured data for the weekly view.

## License

MIT
