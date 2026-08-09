import datetime

college_name = "Bhaktapur Multiple Campus"

start_date = "2025-05-01"

exams = [
    ("Python Programming", 0),
    ("Data Structures", 3),
    ("Database Systems", 6),
    ("Computer Networks", 10),
    ("Mathematics", 14),
]


def parse_date(date_str):
    parts = date_str.split("-")
    return datetime.datetime(int(parts[0]), int(parts[1]), int(parts[2]))


def get_exam_date(start_str, days):
    date = parse_date(start_str) + datetime.timedelta(days=days)
    return date.strftime("%Y-%m-%d")


def print_schedule(start_str, exams):
    print(college_name)
    print("Exam Schedule\n")

    for subject, days in exams:
        print(f"{subject}: {get_exam_date(start_str, days)}")


print_schedule(start_date, exams)
