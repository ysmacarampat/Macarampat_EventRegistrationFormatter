# Event Registration Formatter - Version 3
# Added date formatting using the datetime module

from datetime import date

first_name = input("Enter student first name: ")
last_name = input("Enter student last name: ")
section = input("Enter section: ")
event_name = input("Enter event name: ")

try:
    year = int(input("Enter event year: "))
    month = int(input("Enter event month: "))
    day = int(input("Enter event day: "))

    # Clean and format the text
    full_name = first_name.strip() + " " + last_name.strip()
    proper_name = full_name.title()
    name_code = full_name.upper()
    section_formatted = section.strip().upper()
    event_formatted = event_name.strip().title()

    # Format the date (also checks that the date is valid)
    event_date = date(year, month, day)
    month_name = event_date.strftime("%B")
    readable_date = f"{month_name} {event_date.day}, {event_date.year}"

    print("\nStudent Event Registration Summary")
    print("Name:", proper_name)
    print("Name Code:", name_code)
    print("Section:", section_formatted)
    print("Event:", event_formatted)
    print("Event Date:", readable_date)
    print("Language Used: Python")
    print("String Feature Used: strip(), title(), upper()")
    print("Date/Time Feature Used: datetime")
    print("Registration record created successfully.")
except ValueError:
    print("\nInvalid date. Please enter numbers for the year, month (1-12), and day.")
