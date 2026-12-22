def make_greeting(language):
    def greet(name):
        if language.lower() == "hindi":
            print(f"Namaste, {name}")
        elif language.lower() == "english":
            print(f"Hello, {name}")
        else:
            print(f"Hi, {name}")  # fallback
    return greet

hindi_greeter = make_greeting("hindi")
english_greeter = make_greeting("english")

hindi_greeter("Riya")    # Namaste, Riya
english_greeter("Aman")  # Hello, Aman