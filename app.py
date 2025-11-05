def number_pattern(n):
    if (type(n) != int):
        return "Argument must be an integer value."
    elif (n < 1):
        return "Argument must be an integer greater than 0."
    else:
        result = ""
        for i in range(1,n+1):
            result += f"{i} "
        return result.strip()


print(number_pattern(int(input())))