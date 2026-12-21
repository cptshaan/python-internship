usernames = ["riya", "aman_gupta", "sara123", "bob", "neha_sharma", "jo"]

valid_usernames = list(filter(lambda name: len(name) >= 6, usernames))
print(valid_usernames)