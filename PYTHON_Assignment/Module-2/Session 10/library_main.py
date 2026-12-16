import library_utils

late=library_utils.days_late(10, 31)

fine=library_utils.fine_amount(late)

print("Late Days:", late)
print("Fine Amount:", fine)