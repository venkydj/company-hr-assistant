
from database import SessionLocal
from models import LeaveBalance
from models import LeaveBalance, LeaveRequest


def get_leave_balance(employee_id):

    # Create database session
    session = SessionLocal()

    try:
        # Fetch leave balances for the employee
        balances = session.query(LeaveBalance).filter(
            LeaveBalance.employee_id == employee_id
        ).all()

        # Prepare the result
        result = []

        for balance in balances:

            remaining_days = (
                balance.allocated_days - balance.used_days
            )

            result.append({
                "leave_type": balance.leave_type,
                "allocated_days": float(balance.allocated_days),
                "used_days": float(balance.used_days),
                "remaining_days": float(remaining_days)
            })

        return result

    finally:
        # Always close the database session
        session.close()


def get_leave_history(employee_id):

    # Create database session
    session = SessionLocal()

    try:
        # Fetch leave requests for the employee
        requests = session.query(LeaveRequest).filter(
            LeaveRequest.employee_id == employee_id
        ).order_by(
            LeaveRequest.applied_at.desc()
        ).all()

        result = []

        for request in requests:

            result.append({
                "request_id": request.request_id,
                "leave_type": request.leave_type,
                "from_date": str(request.from_date),
                "to_date": str(request.to_date),
                "reason": request.reason,
                "status": request.status
            })

        return result

    finally:
        session.close()

