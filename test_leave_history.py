
from services.leave_service import get_leave_history

# Test with employee ID 101
history = get_leave_history(101)

print("\nEmployee Leave History\n")

if not history:
    print("No leave requests found.")

else:
    for request in history:

        print("Request ID:", request["request_id"])
        print("Leave Type:", request["leave_type"])
        print("From:", request["from_date"])
        print("To:", request["to_date"])
        print("Reason:", request["reason"])
        print("Status:", request["status"])
        print("-------------------------")
