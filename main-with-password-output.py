import os
import re
from tkinter import Tk
from tkinter.filedialog import askopenfilename

print("=== Email & Password Splitter (Valid Email + No Duplicates) ===")

# Tkinter hidden window
root = Tk()
root.withdraw()

print("➡ যেই ফাইল থেকে email / password আলাদা করতে চাও সেটি সিলেক্ট করো...")
input_file = askopenfilename(
    title="Select Your Data File",
    filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
)

if not input_file:
    print("❌ কোনো ফাইল সিলেক্ট করা হয়নি!")
    exit()

# Output filenames
email_output = os.path.splitext(input_file)[0] + "_email.txt"
pass_output  = os.path.splitext(input_file)[0] + "_password.txt"

# Regex for ANY valid email
valid_email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

email_set = set()     # to remove duplicates
email_list = []       # store unique ordered emails
pass_list = []

# Read file
with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

# Process lines
for line in lines:
    line = line.strip()
    if ":" in line:
        email, password = line.split(":", 1)

        # Check valid email
        if re.match(valid_email_regex, email):

            # Avoid duplicates
            if email not in email_set:
                email_set.add(email)
                email_list.append(email)
                pass_list.append(password)

# Write Email file
with open(email_output, "w", encoding="utf-8") as g:
    g.write("\n".join(email_list))

# Write Password file
with open(pass_output, "w", encoding="utf-8") as p:
    p.write("\n".join(pass_list))

print("\n✅ কাজ সম্পন্ন হয়েছে!")
print("➡ Unique + Valid Email File:", email_output)
print("➡ Password File:", pass_output)
print("🟢 Duplicate Email successfully removed.")
