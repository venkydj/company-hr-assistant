
from database import SessionLocal
from models import LeaveRequest

session = SessionLocal()

try:
    requests = session.query(LeaveRequest).filter(
        LeaveRequest.employee_id == 101
    ).all()

    print("Leave requests retrieved successfully!")

    for request in requests:
        print(
            "Request ID:", request.request_id,
            "| Leave Type:", request.leave_type,
            "| From:", request.from_date,
            "| To:", request.to_date,
            "| Status:", request.status
        )

finally:
    session.close()
