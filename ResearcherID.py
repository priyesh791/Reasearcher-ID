
print("==== Researcher ID & Profile Generator ====")

first = input("Enter your First Name : ").strip().title()
last = input("Enter your Last Name : ").strip().title()
subject = input("Enter your Subject : ").strip().upper()

full_name = first + " " + last
research_id = first[:3].upper() + "-" + last[:2].upper() + "-" + subject[:3]

print("\n--- Your Researcher Profile ---")
print("Full Name: ", full_name)
print("Subject: ", subject)
print("Research ID : ", research_id)
