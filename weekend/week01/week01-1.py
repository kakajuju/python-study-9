# [파이썬 주말 실습 과제]
# 지금까지 배운 조건문, 반복문, 리스트, 2차원 리스트, 문자열 메서드, 딕셔너리를 활용해 풀어보세요.
# week01.py와 같이 5번만 바로 실행돼요. 1~4번도 실행하려면 해당 풀이를 감싼 따옴표 두 줄을 지우세요.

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
# 다음 줄부터 닫는 따옴표까지는 문자열이라 현재 1번 풀이는 실행되지 않아요.
'''
# 1번도 실행해 보려면 이 블록의 여는 따옴표 줄과 닫는 따옴표 줄을 지우면 돼요.
# while True는 아래에서 break를 만날 때까지 비밀번호 입력부터 다시 반복해요.
while True:
    pw = input('비밀번호 입력: ')

    # 새 입력을 받을 때마다 숫자와 글자를 아직 못 찾았다는 뜻으로 False부터 시작해요.
    ins_digit = False   #숫자확인
    ins_alpha = False   #문자확인

    # 문자열을 for로 돌면 i에 글자가 한 개씩 들어와요. 예를 들어 ab3이면 a → b → 3 순서예요.
    for i in pw:
        # 현재 글자가 숫자이면 True로 기록해요. 다음 글자에서 조건이 거짓이어도 이 값은 유지돼요.
        if i.isdigit():
            ins_digit = True
        # isalpha()는 글자인지 확인해요. 한글 같은 다른 언어의 글자에도 True가 나와요.
        if i.isalpha():
            ins_alpha = True

    # 이번 입력은 통과로 시작하고, 어긴 규칙이 하나라도 발견되면 False로 바꿔요.
    ins_pass = True

    # 각 if를 따로 검사하므로 여러 규칙을 어기면 해당 메시지가 모두 출력돼요.
    if len(pw) < 8:
        print('8자 이상이어야 합니다')
        ins_pass = False
    # in으로 비밀번호 안에 스페이스가 한 칸이라도 있는지 확인해요.
    if ' ' in pw:
        print('공백을 포함할 수 없습니다')
        ins_pass = False
    # not은 True와 False를 뒤집어요. 숫자를 못 찾았다면 not ins_digit은 True예요.
    if not ins_digit:
        print('숫자를 1개 이상 포함해야 합니다')
        ins_pass = False
    # 글자를 한 번도 찾지 못했다면 ins_alpha가 False로 남아 이 조건이 참이 돼요.
    if not ins_alpha:
        print('영문자를 1개 이상 포함해야 합니다')
        ins_pass = False

    # 모든 규칙을 통과했으면 break가 while을 끝내요. 실패했으면 while 위로 돌아가 다시 입력받아요.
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

# .lower(), .replace(), .split(), for, 딕셔너리의 .get(키, 기본값), .items(), max()

'''
s = 'Python is fun. Python is easy! Learning python is FUN?'
# strip()은 양끝 공백을 지우고 lower()는 소문자로 바꿔요. Python과 python이 같은 단어가 돼요.
s2 = s.strip().lower()
# i에 문장부호가 한 개씩 들어와요. replace로 그 기호를 빈 문자열로 바꾼 결과를 s2에 다시 넣어요.
for i in '.,!?':
    s2 = s2.replace(i,'')

# split()은 공백을 기준으로 문장을 단어 리스트로 나눠요. counts는 단어별 횟수를 담을 딕셔너리예요.
words = s2.split()
counts = {}

# word에 단어가 하나씩 들어와요. get(word, 0)은 이미 센 횟수를 가져오고 처음 본 단어면 0을 돌려줘요.
# 여기에 1을 더해 counts[word]에 저장해요. python은 처음에 1, 두 번째에 2가 돼요.
for word in words:
    counts[word] = counts.get(word, 0) + 1

# items()는 (단어, 횟수)를 쌍으로 꺼내요. 처음 등장한 단어부터 순서대로 출력해요.
for word, count in counts.items():
    print(word, count)

# values()로 횟수만 꺼내고 max()로 그중 가장 큰 값인 3을 구해요.
top_count = max(counts.values())

# python과 is는 둘 다 3번 나오지만, 먼저 저장된 python에서 break하므로 python을 출력해요.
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
# input()의 결과는 문자열이에요. 숫자 범위를 만들 때 int(limit)으로 정수로 바꿔요.
limit = input('n을 입력하세요 : ')
# 소수로 판정된 수를 찾은 순서대로 담을 빈 리스트를 만들어요.
primes = []
# 바깥 for는 검사할 수 i를 2부터 입력값까지 하나씩 골라요.
# range는 끝값을 포함하지 않아서 입력값에 1을 더해요. 9를 입력하면 i는 2부터 9까지예요.
for i in range(2, int(limit) + 1):
    # i 하나를 고르면 안쪽 for에서 나눌 수 v를 2부터 제곱근의 정수 부분까지 바꿔 가며 검사해요.
    # 약수의 곱셈 짝 중 작은 쪽은 제곱근 이하예요. 9라면 제곱근이 3이라 v는 2, 3이에요.
    for v in range(2, int(i**0.5) + 1):
        # %는 나머지예요. 9 % 2는 1이라 계속 검사하고, 9 % 3은 0이라 약수를 찾은 거예요.
        # break는 안쪽 for만 끝내요. 아래 else를 건너뛰고 바깥 for에서 다음 i를 골라요.
        if i % v == 0:
            break
    else:
        # 이 else는 안쪽 for와 같은 들여쓰기예요. 안쪽 for가 break 없이 끝나면 i를 리스트에 넣어요.
        # i가 2이면 range(2, 2)가 비어 있어요. 0번 반복해도 break가 없었으므로 2를 넣어요.
        primes.append(i)
# 바깥 for가 모두 끝나면 소수 리스트와 len(primes)로 구한 개수를 출력해요.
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
# 바깥 리스트에 행이 3개 있어요. 각 행의 'O' 5개가 빈 좌석이에요.
a = [ ['O','O','O','O','O'], ['O','O','O','O','O'], ['O','O','O','O','O'] ]

while True:
    choice = input('행 열을 띄어서 입력하세요 (종료는 q) : ').strip()

    # q를 입력하면 좌석 번호로 바꾸기 전에 반복을 끝내요.
    if choice == 'q':
        break

    # '1 2'를 공백으로 나누면 ['1', '2']가 돼요. int()로 각각 정수로 바꿔요.
    seat = choice.split()
    row = int(seat[0])
    col = int(seat[1])

    # 행은 1~3, 열은 1~5여야 해요. 범위를 벗어나면 continue로 다음 입력을 받아요.
    if row < 1 or row > 3 or col < 1 or col > 5:
        print('없는 좌석입니다.')
        continue

    # 리스트의 위치는 0부터 세므로 1행 2열은 a[0][1]이에요.
    # 이미 'X'이면 안내하고, 빈 좌석이면 'X'로 바꿔요.
    if a[row - 1][col - 1] == "X":
        print("이미 예약된 좌석입니다.")
    else:
        a[row - 1][col - 1] = "X"
        print(f"{row}행 {col}열 예약 완료")

# q로 while을 벗어나면 첫 행 번호를 1로 시작하고 빈 좌석 수를 세요.
row_num = 1
remaining = 0

for row in a:
    # end=" "는 줄바꿈 대신 공백을 붙여 행 번호와 좌석을 같은 줄에 출력해요.
    print(f"{row_num}행:", end=" ")
    for v in row:
        print(v, end=" ")
        if v == "O":
            remaining += 1
    # 한 행을 다 출력했을 때 줄을 바꾸고 다음 행 번호로 넘어가요.
    print()
    row_num += 1

print("남은 좌석:", remaining)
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

# 월요일 명단을 앞에서부터 돌면서 화요일에도 있으면 all_day에 담아요.
# 화요일 명단에 없는 학생은 월요일에만 출석했으므로 mon_day에 담아요.
for i in mon:
    if i in tue:
        all_day.append(i)
    else:
        mon_day.append(i)

# 화요일 명단을 앞에서부터 돌면서 월요일 명단에 없는 학생만 담아요.
# append()는 리스트 끝에 붙이므로 각 명단에서 학생이 나온 순서가 유지돼요.
for i in tue:
    if i not in mon:
        tue_day.append(i)

# 리스트를 +로 이어 붙이고 len()으로 전체 인원을 세요. 한 학생은 한 그룹에만 들어가요.
count = len(all_day + mon_day + tue_day)

print('이틀 모두: ',all_day)
print('월요일만:',mon_day)
print('화요일만:',tue_day)
print('출석한 학생 수:',count)
