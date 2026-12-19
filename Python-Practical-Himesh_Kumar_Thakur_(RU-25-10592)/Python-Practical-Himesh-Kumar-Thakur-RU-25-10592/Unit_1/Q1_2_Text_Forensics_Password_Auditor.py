# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 1
# Question Number: 1.2

import string

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Characters:", len(paragraph))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindromes = [w for w in words if len(w) > 1 and w.lower().strip(string.punctuation) ==
               w.lower().strip(string.punctuation)[::-1]]
print("Palindrome words:", palindromes or "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask email addresses and phone-like digit sequences in the preview.
masked = paragraph
import re
masked = re.sub(r'([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+)', r'\\1***\\2', masked)
masked = re.sub(r'\\b(\\d{2})\\d{4,}(\\d{2})\\b', r'\\1****\\2', masked)
print("Masked preview:", masked[:160])

rules = [
    (len(password) >= 10, "At least 10 characters"),
    (any(c.islower() for c in password) and any(c.isupper() for c in password), "Mixed case"),
    (any(c.isdigit() for c in password), "Contains a digit"),
    (any(not c.isalnum() and not c.isspace() for c in password), "Contains a symbol"),
    (" " not in password, "No spaces")
]
score = sum(ok for ok, _ in rules)
print("\\n--- PASSWORD POLICY ---")
for ok, label in rules:
    print(("PASS" if ok else "FAIL") + " - " + label)
print(f"Strength score: {score}/5")
