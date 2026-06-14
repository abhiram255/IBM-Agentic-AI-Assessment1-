from langchain_core.tools import tool

from studentdb import students


# =========================================================
# TOOL FUNCTIONS
# =========================================================

@tool
def attendance_calculator(
    total_classes: int,
    attended_classes: int
) -> str:
    """
    Calculate attendance percentage
    and exam eligibility.
    """

    percentage = (
        attended_classes / total_classes
    ) * 100

    status = (
        "Eligible for Exam"
        if percentage >= 75
        else "Not Eligible for Exam"
    )

    return (
        f"Attendance Percentage: "
        f"{percentage:.2f}%\n"
        f"Status: {status}"
    )


@tool
def result_calculator(
    mark1: int,
    mark2: int,
    mark3: int,
    mark4: int,
    mark5: int
) -> str:
    """
    Calculate average marks,
    grade, and pass or fail status.
    """

    marks = [
        mark1,
        mark2,
        mark3,
        mark4,
        mark5
    ]

    average = sum(marks) / 5

    if average >= 90:
        grade = "A"

    elif average >= 75:
        grade = "B"

    elif average >= 60:
        grade = "C"

    else:
        grade = "D"

    status = (
        "PASS"
        if average >= 50
        else "FAIL"
    )

    return (
        f"Average Marks: {average:.2f}\n"
        f"Grade: {grade}\n"
        f"Result: {status}"
    )


@tool
def fee_balance_calculator(
    total_course_fee: float,
    amount_paid: float
) -> str:
    """
    Calculate pending fee amount.
    """

    pending = (
        total_course_fee
        - amount_paid
    )

    return (
        f"Pending Fee: Rs.{pending:.2f}"
    )


@tool
def library_fine_calculator(
    delayed_days: int
) -> str:
    """
    Calculate library fine.
    """

    fine = delayed_days * 5

    return (
        f"Library Fine: Rs.{fine}"
    )


@tool
def hostel_fee_calculator(
    monthly_hostel_fee: float,
    months_stayed: int
) -> str:
    """
    Calculate total hostel fee.
    """

    total = (
        monthly_hostel_fee
        * months_stayed
    )

    return (
        f"Total Hostel Fee: Rs.{total:.2f}"
    )


@tool
def student_information_tool(
    student_id: int
) -> str:
    """
    Fetch student details
    using a student ID.
    """

    student_id = str(student_id)

    student = students.get(student_id)

    if not student:
        return "Student not found"

    return (
        f"Student ID: {student_id}\n"
        f"Name: {student['name']}\n"
        f"Branch: {student['branch']}\n"
        f"Year: {student['year']}"
    )


# =========================================================
# TOOL REGISTRY
# =========================================================

TOOLS = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information_tool
]
