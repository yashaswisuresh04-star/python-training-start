#Task-1
print("Task1")
x=256
y=256

a=257
b=257

is_same_identity=a is b
is_same_value= a==b

status=None

print(f"""
Memory address of x:{id(x)}
Memory address of y:{id(y)}
Memory address of a:{id(a)}
Memory address of b:{id(b)}
Same Identity:{is_same_identity}
Same Value:{is_same_value}
Status type:{type(status)}
Status id:{id(status)}""")
#Task2-Advanced I/O and Type Casting Pipeline

print("Task2")
hourly_rate=float(input("Enter the hourly rate:"))
hours_worked=int(input("Enter the hors worked:"))
tax_bracket=float(input("Enter tax bracket(eg. 0.2 for 20%)"))
gross_pay=hourly_rate*hours_worked
net_pay=(gross_pay(gross_pay*tax_bracket))

print(f'''Data type of
hourly_rate{type(hourly_rate)}
Data type of
hours_worked{type(hours_worked)}
Data type of
tax_bracket{type(tax_bracket)}''')
print(f"Gross Pay:{gross_pay}")
print(f"net_pay:{net_pay}")
#task-3 Precision Engineering with F-Strings
print("Task3")
print("OFFICIAL PAYSLIP".center(40, "="))
print("Hourly Rate:".ljust(25) + f"₹{hourly_rate:.3f}")
print("Hours Worked:".ljust(25) + f"₹{hours_worked:.3f}")
print("Tax Bracket:".ljust(25) + f"₹{tax_bracket:.3f}")
print("Gross Pay:".ljust(25) + f"₹{gross_pay:.3f}")
print("Net Pay:".ljust(25) + f"₹{net_pay:.3f}")
print("=" * 40)
#task4-Complex Expressions & Operator Precedence
print("Task4")
a=10
b=5
c=2
d=3
e=2
f=8
g=3
result=((a+b)c)/(d*e)-f|g
is_valid=result>0 and result!=None
print("Result:",result)
print("Is valid:",is_valid)
#Task5-Bitwise Permissions & Flag Manipulation
print("Task5")
GUEST=1 #0001
USER=2 #0010
ADMIN=4 #0100
SUPERUSER=8 #1000
current_access=GUEST|USER
NEW_SECURE_LEVEL=ADMIN<<1
has_user=current_access&USER
current_access=current_access^GUEST

print("Guest:",GUEST,bin(GUEST))
print("User:",USER,bin(USER))
print("Admin:",ADMIN,bin(ADMIN))
print("SuperUser:",SUPERUSER,bin(SUPERUSER))

print("\nCurrent Access:",current_access,bin(current_access))
print("New Secure Level:",NEW_SECURE_LEVEL,bin(NEW_SECURE_LEVEL))
print("Has USER permissions:",has_user,bin(has_user))