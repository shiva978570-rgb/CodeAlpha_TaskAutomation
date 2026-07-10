import re

# Read input file
with open("emails.txt", "r") as file:
    content = file.read()

# Extract emails using regex
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)

# Save emails to output file
with open("extracted_emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Email extraction completed successfully!")
print(f"Total Emails Found: {len(emails)}")