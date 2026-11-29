# [파이썬 주말 실습 과제]
# 지금까지 배운 조건문, 반복문, 리스트, 2차원 리스트, 문자열 메서드, 딕셔너리를 활용해 풀어보세요.

# ──────────────────────────────
# 문제1) 비밀번호 검사기 [문자열 메서드, 조건문, while]
# 비밀번호를 입력 받아서 아래 규칙을 모두 지키는지 검사하세요.
# - 8자 이상
# - 공백 포함 불가 > strip()
# - 숫자 1개 이상 포함
# - 영문자 1개 이상 포함
# 지키지 않은 규칙을 모두 출력하고, 통과할 때까지 다시 입력 받으세요.

# 입력 예) abc 123
# 출력 예)
# 8자 이상이어야 합니다
# 공백을 포함할 수 없습니다
# 입력 예) abcdefgh
# 출력 예)
# 숫자를 1개 이상 포함해야 합니다
# 입력 예) pass1234
# 출력 예)
# 사용 가능한 비밀번호입니다
'''
while True:
    pw = input('비밀번호 입력: ')

    ins_digit = False   #숫자확인
    ins_alpha = False   #문자확인

    for i in pw:
        if i.isdigit():
            ins_digit = True
        if i.isalpha():
            ins_alpha = True

    ins_pass = True   # 규칙을 하나라도 어기면 False

    if len(pw) < 8:
        print('8자 이상이어야 합니다')
        ins_pass = False
    if ' ' in pw:
        print('공백을 포함할 수 없습니다')
        ins_pass = False
    if not ins_digit:
        print('숫자를 1개 이상 포함해야 합니다')
        ins_pass = False
    if not ins_alpha:
        print('영문자를 1개 이상 포함해야 합니다')
        ins_pass = False

    if ins_pass:
        print("사용 가능한 비밀번호입니다:", pw)
        break
'''
# ──────────────────────────────
# 문제2) 단어 빈도 세기 [문자열 메서드, 딕셔너리, for]
# s = 'Python is fun. Python is easy! Learning python is FUN?'
# - 문장부호(. , ! ?)를 제거하고 대소문자를 구분하지 않도록 바꾸세요.
# - 각 단어가 몇 번 나왔는지 딕셔너리로 세서 출력하세요.
# - 가장 많이 나온 단어와 횟수를 출력하세요. (동점이면 먼저 나온 단어)

# 출력 예)
# python 3
# is 3
# fun 2
# easy 1
# learning 1
# 가장 많이 나온 단어: python 3
'''
s = 'Python is fun. Python is easy! Learning python is FUN?'
s2 = s.strip().lower()
for i in '.,!?':
    s2 = s2.replace(i,'')

words = s2.split()
counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(word, count)
    
top_count = max(counts.values())

for word, count in counts.items():
    if count == top_count:
        print('가장 많이 나온 단어:', word, count)
        break
'''

# ──────────────────────────────
# 문제3) 소수 찾기 [중첩 반복, break, for-else]
# 숫자 N을 입력 받아서 2부터 N까지의 소수(1과 자기 자신으로만 나누어떨어지는 수)를
# 리스트에 담아 출력하고, 개수도 출력하세요.

# 입력 예) 30
# 출력 예)
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
# 소수의 개수: 10
'''
limit = input('n을 입력하세요 : ')
primes = []
for i in range(2, int(limit) + 1):
    for v in range(2, int(i**0.5) + 1):
        if i % v == 0:
            break
    else:
        primes.append(i)
print(primes)
print('소수의 개수:', len(primes))
'''



# ──────────────────────────────
# 문제4) 좌석 예약 [2차원 리스트, while, 조건문]
# 3행 5열 좌석을 모두 'O'(빈 좌석)로 만드세요.
# '행 열' 을 입력 받아 예약하고 'X' 로 바꾸세요. 'q' 를 입력하면 종료합니다.
# - 이미 예약된 좌석이면 '이미 예약된 좌석입니다'
# - 범위를 벗어나면 '없는 좌석입니다'
# 종료할 때 좌석표와 남은 좌석 수를 출력하세요.

# 입력 예) 1 2 → 1행 2열 예약 완료
# 입력 예) 1 2 → 이미 예약된 좌석입니다
# 입력 예) 4 1 → 없는 좌석입니다
# 입력 예) 3 5 → 3행 5열 예약 완료
# 입력 예) q
# 출력 예)
# 1행: O X O O O
# 2행: O O O O O
# 3행: O O O O X
# 남은 좌석: 13

'''
a = [ ['O','O','O','O','O'], ['O','O','O','O','O'], ['O','O','O','O','O'] ]

while True:
    choice = input('행 열을 띄어서 입력하세요 (종료는 q) : ').strip()
    
    if choice == 'q':
        break
    
    seat = choice.split()

    row = int(seat[0])
    col = int(seat[1])

    if row < 1 or row > 3 or col < 1 or col > 5:
        print('없는 좌석입니다.')
        continue


    # 1행 2열은 리스트에서 a[0][1]이에요.
    if a[row - 1][col - 1] == "X":
        print("이미 예약된 좌석입니다.")
    else:
        a[row - 1][col - 1] = "X"
        print(f"{row}행 {col}열 예약 완료")

row_num = 1
remaining = 0

for row in a:
    print(f"{row_num}행:", end=" ")
    for v in row:
        print(v, end=" ")
        if v == "O":
            remaining += 1
    print()
    row_num += 1

print("남은 좌석:", remaining)

row_num = 1
'''
# ──────────────────────────────
# 문제5) 출석부 비교 [리스트, in / not in]
# mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
# tue = ['이영희', '최지우', '한별', '김철수', '오세훈']
# 아래 항목을 각각 리스트로 만들어 출력하세요. (원래 순서 유지)
# - 이틀 모두 출석한 학생
# - 월요일에만 출석한 학생
# - 화요일에만 출석한 학생
# - 한 번이라도 출석한 학생 수

# 출력 예)
# 이틀 모두: ['김철수', '이영희', '최지우']
# 월요일만: ['박민수', '정하늘']
# 화요일만: ['한별', '오세훈']
# 출석한 학생 수: 7

mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
tue = ['이영희', '최지우', '한별', '김철수', '오세훈']


all_day = []
mon_day = []
tue_day = []

for i in mon:
    if i in tue:
        all_day.append(i)
    else:
        mon_day.append(i)

for i in tue:
    if i not in mon:
        tue_day.append(i)

count = len(all_day + mon_day + tue_day)

print('이틀 모두: ',all_day)
print('월요일만:',mon_day)
print('화요일만:',tue_day)
print('출석한 학생 수:',count)