Event Registration Formatter

Student: Yusuf S. Macarampat
Section: Rosal
Language Used: Python

Description

This program registers a student for a school event. It asks for the student's name, section, event name, and event date. It cleans messy text input and displays the event date in a readable format.

Features
Displays the student's full name in proper format and in uppercase
Displays the section in uppercase
Cleans and formats the event name
Displays the event date in a readable format (e.g., June 3, 2026)
Shows an error message for invalid dates instead of crashing
String Methods Used
strip() removes extra spaces at the start and end of the input
title() capitalizes the first letter of each word
upper() converts text to uppercase
Date/Time Feature Used
datetime module: date() creates and validates the date, and strftime("%B") gets the month name
How to Run
Make sure Python is installed.
Run the file: python event_registration.py
Answer the prompts.
Sample Input and Output
Enter student first name:   juan
Enter student last name: dela cruz
Enter section: magnesium
Enter event name:   science fair
Enter event year: 2026
Enter event month: 6
Enter event day: 3

Student Event Registration Summary
Name: Juan Dela Cruz
Name Code: JUAN DELA CRUZ
Section: MAGNESIUM
Event: Science Fair
Event Date: June 3, 2026
Language Used: Python
String Feature Used: strip(), title(), upper()
Date/Time Feature Used: datetime
Registration record created successfully.
Version History
Version	Commit Message	What Changed
1	Initial version - basic input and output	Asks for inputs and displays them without formatting
2	Added string formatting	Cleaned and formatted the name, section, and event name
3	Added date formatting	Displays the event date in a readable format using datetime
