def calculate(expression):
    tokens = expression.split()
    # Process multiplication and division first
    i = 0
    while i < len(tokens):
        if tokens[i] == '*':
            left = tokens[i-1]
            right = tokens[i+1]
            tokens = tokens[:i-1] + [str(int(left) * int(right))] + tokens[i+2:]
            i = 0  # restart the loop as the list has changed
        elif tokens[i] == '/':
            left = tokens[i-1]
            right = tokens[i+1]
            tokens = tokens[:i-1] + [str(int(left) // int(right))] + tokens[i+2:]
            i = 0
        else:
            i += 1
    # Process addition and subtraction
    result = int(tokens[0])
    i = 1
    while i < len(tokens):
        operator = tokens[i]
        next_num = int(tokens[i+1])
        if operator == '+':
            result += next_num
        elif operator == '-':
            result -= next_num
        i += 2
    return result

# Test the fix
print(calculate("5 + 7 * 2"))  # Should output 19