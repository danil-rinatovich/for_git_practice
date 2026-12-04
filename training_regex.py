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

import re


match = re.search(r'f[0-9]{1,3}[vr]', input())

if match:
    print(f'{match.group()} {match.start()} {len(match.group())}')
else:
    print('NO')















