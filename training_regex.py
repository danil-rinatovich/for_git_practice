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


match = re.search(r'\[[^\]]+\]\{[^\}]+\}', input())

if match:
    print(*match.group()[1:-1].split(']{'), sep='\n')
else:
    print('NO')
















