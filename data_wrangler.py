"""
DATA WRANGLER – ANALYTICS TOOL
Data Structures Mini-Project
Demonstrates strings, lists, tuples, sets, and dictionaries.
"""
import re

# 1. STRINGS AND STRING METHODS
raw_data = """
 Alice , ALICE@EMAIL.COM , 24
bob, bob@email.com, 30
CHARLIE, charlie@email.com, 24
 alice , alice@email.com , 24
Diana, diana@spam.com, 28
Evan, , 22
Frank, frank@company.org, 26
"""

print("=" * 60)
print("DATA WRANGLER - ANALYTICS TOOL")
print("=" * 60)
print("\n1. STRING CLEANING")
print("-" * 60)
print("Raw data:")
print(raw_data)

records = raw_data.strip().split("\n")
cleaned_users = []

for record in records:
    fields = record.split(",")
    if len(fields) != 3:
        continue
    name = fields[0].strip().title()
    email = fields[1].strip().lower()
    age_text = fields[2].strip()
    if not age_text.isdigit():
        print("Skipping record with invalid age:", record)
        continue
    cleaned_users.append({"name": name, "email": email, "age": int(age_text)})

# Remove duplicate records while preserving order.
unique_users = []
seen_records = set()
for user in cleaned_users:
    key = (user["name"], user["email"], user["age"])
    if key not in seen_records:
        unique_users.append(user)
        seen_records.add(key)

print("\nCleaned and de-duplicated user records:")
for user in unique_users:
    print(user)

# 2. LISTS AND LIST COMPREHENSIONS
print("\n2. LIST PROCESSING")
print("-" * 60)
names = [user["name"] for user in unique_users]
print("All cleaned names:", names)

valid_email_users = [
    user["name"] for user in unique_users
    if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", user["email"])
]
print("Names with valid email addresses:", valid_email_users)

names.append("Guest")
print("After append('Guest'):", names)
names.sort()
print("After sort():", names)
if "Guest" in names:
    names.remove("Guest")
print("After remove('Guest'):", names)

# 3. TUPLES AND TUPLE METHODS
print("\n3. TUPLE CONFIGURATION")
print("-" * 60)
CONFIG = (100, "Guest", "v1.2")
max_records, default_role, version = CONFIG
print("Configuration tuple:", CONFIG)
print("Maximum records:", max_records)
print("Default role:", default_role)
print("Version:", version)
print("Count of 'Guest' in CONFIG:", CONFIG.count("Guest"))
print("Index of version in CONFIG:", CONFIG.index("v1.2"))

# 4. SETS AND SET METHODS
print("\n4. SET OPERATIONS")
print("-" * 60)
email_domains = {
    user["email"].split("@")[1]
    for user in unique_users
    if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", user["email"])
}
banned_domains = {"spam.com", "blocked.com"}
allowed_domains = email_domains.difference(banned_domains)
banned_user_domains = email_domains.intersection(banned_domains)
print("Unique email domains:", sorted(email_domains))
print("Banned domains:", sorted(banned_domains))
print("Allowed domains (difference):", sorted(allowed_domains))
print("Domains found in banned list (intersection):", sorted(banned_user_domains))

banned_users = [
    user["name"] for user in unique_users
    if "@" in user["email"] and user["email"].split("@")[-1] in banned_domains
]
print("Users registered with banned domains:", banned_users)

# 5. DICTIONARIES AND DICTIONARY COMPREHENSIONS
print("\n5. DICTIONARY ANALYSIS")
print("-" * 60)
name_age = {user["name"]: user["age"] for user in unique_users}
print("Name-to-age dictionary:", name_age)
over_25 = {name: age > 25 for name, age in name_age.items()}
print("\nUser age category (over 25 = True):")
for name, is_over_25 in over_25.items():
    category = "Over 25" if is_over_25 else "25 or below"
    print(f"{name:<12} : {is_over_25} ({category})")

# 6. FINAL STATISTICAL SUMMARY
print("\n6. FINAL STATISTICAL SUMMARY")
print("-" * 60)
total_users = len(unique_users)
users_with_valid_email = len(valid_email_users)
users_over_25 = sum(over_25.values())
print("Total unique users:", total_users)
print("Users with valid email:", users_with_valid_email)
print("Users without a valid email:", total_users - users_with_valid_email)
print("Unique email domains:", len(email_domains))
print("Users with banned email domains:", len(banned_users))
print("Users over 25:", users_over_25)
print("\nData analysis completed successfully.")
