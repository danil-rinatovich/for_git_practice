import re


# pattern = re.findall(r"M\d+", input())
# match = [re.findall(r'\d+', i) for i in pattern]
# lst = [int(j) for i in match for j in i]
# res = []
#
# for i in lst:
#     if 0 < i < 111:
#         res.append(i)
#
# if pattern and res:
#     print(len(res))
# else:
#     print(0)

# text = input()
# match = re.search(r'.*Z', text)
#
# if match:
#     z = match.group().rfind('Z')
#     print(len(text) - z)
# else:
#     print('FAIL')

import re


match = re.search(r'[А-ЯЁ]{2}\.\d{2}(/А|/Б)?', input())

if match:
    print(match.group())
    print(match.start())
    print(match.end())
    print('YES' if '/А' in match.group() or '/Б' in match.group() else 'NO')
    print(len(match.group()))

else:
    print('NO')
















