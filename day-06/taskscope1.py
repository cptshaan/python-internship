call_count = 0

def track_calls():
    global call_count
    call_count += 1

# Call it 4 times
track_calls()
track_calls()
track_calls()
track_calls()

print("Final count:", call_count)  