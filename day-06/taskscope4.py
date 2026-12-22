def outer_function():
    status = "pending"

    def inner_function():
        nonlocal status
        status = "completed"

    inner_function()
    print("Final status:", status)

outer_function()  # Final status: completed