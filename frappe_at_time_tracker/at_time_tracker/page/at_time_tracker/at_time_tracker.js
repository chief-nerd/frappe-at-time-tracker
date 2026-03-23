frappe.pages['at-time-tracker'].on_page_load = function(wrapper) {
	var page = frappe.make_page(wrapper);
	page.set_title(__('Austrian Time Tracker'));
	
	$(wrapper).find('.layout-main-section').empty().append(`
		<div class="at-time-tracker-container" style="padding: 20px;">
			<div class="daily-punch-section text-center" style="margin-bottom: 40px;">
				<h3 style="margin-bottom: 20px;">${__('Daily Time Tracking')}</h3>
				<div class="btn-group-lg">
					<button class="btn btn-primary btn-checkin" style="width: 150px; height: 100px; margin: 10px; font-size: 1.5rem;">${__('IN')}</button>
					<button class="btn btn-warning btn-break" style="width: 150px; height: 100px; margin: 10px; font-size: 1.5rem;">${__('BREAK')}</button>
					<button class="btn btn-danger btn-checkout" style="width: 150px; height: 100px; margin: 10px; font-size: 1.5rem;">${__('OUT')}</button>
				</div>
				<div class="status-indicator" style="margin-top: 20px; font-weight: bold; font-size: 1.2rem;">
					${__('Loading current status...')}
				</div>
			</div>
			
			<div class="weekly-view-section">
				<div class="row align-items-center mb-3">
					<div class="col-6"><h3>${__('Weekly Review')}</h3></div>
					<div class="col-6 text-right">
						<button class="btn btn-default btn-prev-week"><i class="fa fa-chevron-left"></i></button>
						<span class="week-label" style="margin: 0 15px; font-weight: bold;"></span>
						<button class="btn btn-default btn-next-week"><i class="fa fa-chevron-right"></i></button>
					</div>
				</div>
				<div class="weekly-grid-container" style="background: #fff; border: 1px solid #d1d8dd; border-radius: 4px;">
					<!-- Grid will be rendered here -->
					<table class="table table-bordered" style="margin-bottom: 0;">
						<thead>
							<tr>
								<th>${__('Day')}</th>
								<th>${__('Logs')}</th>
								<th>${__('Total')}</th>
								<th>${__('Status')}</th>
							</tr>
						</thead>
						<tbody class="weekly-data-body">
						</tbody>
					</table>
				</div>
			</div>
		</div>
	`);

	// Initial logic to load employee and status
	init_tracker(wrapper);
}

function init_tracker(wrapper) {
	// ... logic to fetch current employee and today's logs ...
	// Update buttons based on state
	update_ui_state(wrapper);
	load_weekly_data(wrapper, moment().startOf('week'));

	$(wrapper).find('.btn-checkin').on('click', () => log_time('IN'));
	$(wrapper).find('.btn-break').on('click', () => log_time('BREAK_START')); // Toggle logic needed
	$(wrapper).find('.btn-checkout').on('click', () => log_time('OUT'));
}

function log_time(type) {
	frappe.call({
		method: 'frappe_at_time_tracker.api.checkin',
		args: {
			employee: frappe.boot.user_info[frappe.session.user].employee_name || frappe.session.user,
			log_type: type
		},
		callback: function(r) {
			if (r.message.status === 'success') {
				frappe.show_alert({message: r.message.message, indicator: 'green'});
				// Refresh UI
			}
		}
	});
}

function load_weekly_data(wrapper, start_date) {
	// ... call get_weekly_summary ...
}

function update_ui_state(wrapper) {
	// ... update buttons and status indicator ...
}
