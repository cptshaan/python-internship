default_settings = {"theme": "light", "font_size": 14, "notifications": True}
user_settings = {"theme": "dark", "font_size": 16}

merged = {**default_settings, **user_settings}
print(merged)