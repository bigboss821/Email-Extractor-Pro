import os
import re
from tkinter import Tk
from tkinter.filedialog import askopenfilename

print("=== Email Extractor (Valid Email + No Duplicates) ===")

# Tkinter hidden window
root = Tk()
root.withdraw()

print("➡ যেই ফাইল থেকে email extract করতে চাও সেটি সিলেক্ট করো...")
input_file = askopenfilename(
    title="Select Your Data File",
    filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
)

if not input_file:
    print("❌ কোনো ফাইল সিলেক্ট করা হয়নি!")
    exit()

# Output filename (only email)
email_output = os.path.splitext(input_file)[0] + "_email.txt"

# Valid email regex
valid_email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

email_set = set()     # for duplicate removal
email_list = []       # keep ordered unique emails

# Read file
with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

# Process lines
for line in lines:
    line = line.strip()

    if ":" in line:
        email = line.split(":", 1)[0].strip()

        # Check valid email
        if re.match(valid_email_regex, email):

            # Check duplicate
            if email not in email_set:
                email_set.add(email)
                email_list.append(email)

# Write only emails
with open(email_output, "w", encoding="utf-8") as g:
    g.write("\n".join(email_list))

print("\n✅ Completed Successfully!")
print("➡ Valid + Unique Email File Created:")
print("   ", email_output)
print("🟢 Password output removed completely.")
