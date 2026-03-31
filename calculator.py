def calculator():
    a=int(input('enter your number'))
    b=int(input('enter your second number'))
    oper=input('enter your operator')
    if oper== '+':
        print(f'sum of {a}  and {b} is {a+b}')
    elif oper=='-':
        print(f'substract of {a}  and {b} is {a-b}')
    elif oper== '*':
        print(f'multiplication of {a}  and {b} is {a*b}')   
    elif oper=='/':
        print(f'division of {a} and {b} is {a/b}')  
    else:
        print("syntax error")               
calculator()        