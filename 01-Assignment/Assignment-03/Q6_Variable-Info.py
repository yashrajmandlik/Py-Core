import sys              # import sys for getsizeof() function

Value1 = int (input ("Enter :"))

print(type(Value1))
print(id(Value1))
print(sys.getsizeof(Value1))

Value2 = input ("Enter :")

print(type(Value2))
print(id(Value2))
print(sys.getsizeof(Value2))