import re


ads_b = input()
letters = re.search(r'[a-zA-Z]', ads_b)
digits = re.search(r'[0-9]', ads_b)
no_symbol = re.search(r'[^a-zA-Z0-9]', ads_b)
lst = []
for i in range(0, 10):
    lst.append(i)
d = digits.group()


if no_symbol:
    print('INVALID')
    print(no_symbol.group())
    print(no_symbol.start())
elif d[0] in lst:
    print('INVALID')
    print('Starts with digit')
elif letters and digits:
    print('VALID')






