
from services.leave_service import get_leave_balance

# Test with employee ID 101
balances = get_leave_balance(101)

print("\nEmployee Leave Balance\n")

for balance in balances:

    print("Leave Type:", balance["leave_type"])
    print("Allocated:", balance["allocated_days"])
    print("Used:", balance["used_days"])
    print("Remaining:", balance["remaining_days"])
    print("-------------------------")
