# Email-Extractor-Pro
# Email Extractor (Valid & Unique Email Filter)

A simple but powerful Python project that extracts **valid email addresses** from a text file, removes **duplicate emails**, and saves the clean list into a new output file.

The tool also includes a **file selection menu** (GUI popup) so users don’t need to manually type paths.

---

## 🚀 Project Name Suggestions

You may use any of these names for the project:

* **Email Extractor Pro**
* **CleanMail Filter**
* **ValidMail Extractor**
* **MailList Cleaner**
* **PureEmail Collector**
* **Auto Email Filter**

Recommended: **Email Extractor Pro**

---

# 📌 Features

### ✔ Extracts only valid emails

Supports Gmail, Yahoo, Outlook, Hotmail, and all custom domains.

### ✔ Removes duplicate emails

Ensures the output list is clean and unique.

### ✔ GUI file selection

User-friendly file picker using Tkinter — no need to type file paths.

### ✔ Fast and lightweight

Runs on Python 3.10+ and requires **no extra libraries**.

### ❌ Password output removed

Only email addresses are stored — cleaner & safer.

---

# 📂 Input Format

Input file must contain lines in this format:

```
email@example.com:password123
another@gmail.com:pass456
invalid_email::pass
```

Only valid emails are extracted.

---

# 📦 Output

The program creates one file:

```
original_filename_email.txt
```

Contents example:

```
chiko@domain.com
rahim@gmail.com
support@company.org
```

---

# 🛠 Installation

1. Install Python 3.10 or higher
2. No external libraries are required — Tkinter comes built-in with Python

---

# ▶️ How to Run

Open your terminal or command prompt and run:

```
python main.py
```

A popup window will appear — select your input `.txt` file.

---

# 🧠 How It Works (Short Explanation)

* The file is read line by line
* Each line is split at the `:` character
* Email is validated using a regular expression
* Duplicates are removed using a Python set
* Output file is created automatically

---

# 📜 Full Source Code

```python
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
```

---

# 📄 License

This project is free to use and modify.

---

# 🤝 Contributions

Pull requests are welcome! Feel free to improve validation, add GUI, or create an EXE version.

---

# 📧 Support

If you need customization or more features, feel free to ask!
