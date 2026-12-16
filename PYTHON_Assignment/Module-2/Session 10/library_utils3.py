LOAN_DAYS=14

def days_late(issue_day, return_day):
    total_days = return_day - issue_day

    if total_days>LOAN_DAYS:
        return total_days-LOAN_DAYS
    else:
        return 0

def fine_amount(late_days, per_day=2):
    return late_days * per_day

def issue_book(register,member,title,issue_day):
    book = {
        "member": member,
        "title": title,
        "issue_day": issue_day
    }

    register.append(book)

def books_of(register, member):
    titles = []

    for book in register:
        if book["member"] == member:
            titles.append(book["title"])

    return titles