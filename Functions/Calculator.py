
def add (n1,n2):
    """Hesap makinesi(ekleme yapma işlemi)"""
    return n1+n2
def subtract (n1,n2):
    """Çıkarma işlemi"""
    return n1-n2
def multiply (n1,n2):
    """Çarpma işlemi"""
    return n1*n2
def divide (n1,n2):
    """Bölme işlemi"""
    return n1/n2
dictionary = {
    "+": add,
    "-": subtract,
    "/": divide,
    "*": multiply
}

# num1 = 4
# num2 = 8
# sembol = "*"
# calculation_function = dictionary[sembol]
# sonuc = calculation_function(num1, num2)
# print(f"{num1} {sembol} {num2} = {sonuc}")

# num1 = float(input("Hesap yapmak için ilk numaranizi girin\n"))
# for symbol in dictionary:
#     print(symbol)
# operation_symbol= input("Pick an operation \n")
# num2 = float(input("Diğer numara ne olsun \n"))
# answer = dictionary[operation_symbol](num1,num2)
# print(dictionary[operation_symbol](num1,num2))
# choice = input("Type Y to continue calculation - N to otherwise")
# if choice == "y":
#     num1 = answer
# num2 = float(input("Diğer numara ne olsun \n"))
# print(dictionary[operation_symbol](num1,num2))

def calculator():
    
    should_accumulate = True
    num1 = float(input("What is the first number?: \n"))
    
    while should_accumulate:
        for symbol in dictionary:
            print(symbol)
        operation_symbol = input("Pick operation: \n")
        num2 = float(input("What is the next number?: \n"))
        answer = dictionary[operation_symbol](num1,num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")
        
        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to finish \n")
        if choice == "y":
            num1 = answer
        else:
            should_accumulate=False
            print("\n" * 20)
calculator()