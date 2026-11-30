# [파이썬 퀴즈10 - 문자열 처리]

# 문제1)
# 파일 경로 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe' 에서
# 파일 이름 'python.exe' 만 출력하세요. (split 사용)
'''
s = ('C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe')
print(s.split('\\')[8])
'''

# 문제2)
# 문장을 입력 받아서
# - 공백을 제외한 글자 수
# - 단어 수
# - 'the' 가 몇 번 나오는지 (대소문자 구분 없이, 단어 단위)
# 를 출력하세요.

# 2번 테스트 문장
# There is the other theme in THE theater
# -공백제외글자수:32
# -단어수:8
# -the:2
'''

text = input('문장 입려:')
print('공백제외글자수:',len("".join(text.split())))
print('단어수:',len(text.split()))

t_lo = text.lower()
so = {}

for a in t_lo.split():
    if a in so:
        so[a] += 1
    else:
        so[a] = 1

for i, v in so.items():
    if i == 'the':
        print(f"{i}:{v}")
'''




# 문제3)
# 전화번호를 '010-1234-5678' 형식으로 입력 받아서
# 가운데 4자리를 **** 로 바꿔 출력하세요. → 010-****-5678
'''
col = input('번호입력(000-0000-0000):')
num = col[:4] + '****' + col[8:]
print(num)  # ['010-2222-2222']

'''



# 문제4)
# 상품명과 가격을 '상품명:가격' 형식으로 콤마로 구분해 입력 받아서
# 아래처럼 영수증 형태로 출력하세요.
# 입력 예) 사과:3000,우유:2500,빵:4200
# 출력 예)
# 사과          3,000원
# 우유          2,500원
# 빵            4,200원
# ------------------------
# 합계          9,700원

fruit = input("'상품명:가격' 형식으로 콤마로 구분해 입력:")
total = 0
print(fruit)
for i in fruit.split(','):
    n , p = i.split(':')
    p = int(p)
    total += p
    print(f'{n:<10}{p:>8}원')

print('-'*30)
print(f'{'합계:':<10}{total:>8}원')