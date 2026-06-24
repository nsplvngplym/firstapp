import frappe
from frappe.utils.background_jobs import enqueue

@frappe.whitelist()
def ping():
    send_email("Exception on update")
    return "pong"

# comment git hub test
def send_email(message):
    email_args = {
		"recipients": ["nsplvngplym@gmail.com"],
		"message": message,
		"subject": "Error while Pushing",
	}
    enqueue(method=frappe.sendmail, queue='short', timeout=300, **email_args)