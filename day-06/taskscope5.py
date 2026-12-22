mode = "global"  # G - Global scope

def outer_function():
    mode = "enclosing"  # E - Enclosing scope

    def inner_function():
        mode = "local"  # L - Local scope
        print("Inside inner (Local):", mode)
        # To see enclosing/global, you'd need nonlocal/global or no local var

    inner_function()
    print("Inside outer (Enclosing):", mode)

outer_function()
print("At module level (Global):", mode)