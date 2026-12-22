def make_validator(min_value):
    def validate(num):
        return num >= min_value
    return validate

validator_10 = make_validator(10)
validator_50 = make_validator(50)

print(validator_10(5))    # False
print(validator_10(15))   # True
print(validator_50(49))   # False
print(validator_50(50))   # True
print(validator_50(100))  # True