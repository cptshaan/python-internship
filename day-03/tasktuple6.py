admin_permissions = {"read", "write", "delete", "manage_users"}
editor_permissions = {"read", "write"}

# Check if editor can do an admin-only action
action = "delete"

if action in editor_permissions:
    print(f"Editor CAN perform: {action}")
else:
    print(f"Access denied! '{action}' requires admin permissions.")

# Using subset check (editor permissions must be subset of admin for same access)
print("Editor has full admin access?", editor_permissions.issuperset(admin_permissions))