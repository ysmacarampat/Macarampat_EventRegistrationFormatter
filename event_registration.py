# Event Registration Formatter - Version 2
# Added string formatting using strip(), title(), and upper()

first_name = input("Enter student first name: ")
last_name = input("Enter student last name: ")
section = input("Enter section: ")
event_name = input("Enter event name: ")
year = input("Enter event year: ")
month = input("Enter event month: ")
day = input("Enter event day: ")

# Clean and format the text
full_name = first_name.strip() + " " + last_name.strip()
proper_name = full_name.title()
name_code = full_name.upper()
section_formatted = section.strip().upper()
event_formatted = event_name.strip().title()

print("\nStudent Event Registration Summary")
print("Name:", proper_name)
print("Name Code:", name_code)
print("Section:", section_formatted)
print("Event:", event_formatted)
print("Event Date:", month, day, year)
