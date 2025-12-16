x=10
y=14
def validate_number(x):
    if x < 0:
        return False
    else:
        raise ValueError("something is wrong")
    return True
