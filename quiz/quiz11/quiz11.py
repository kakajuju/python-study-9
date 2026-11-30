# [파이썬 퀴즈11 - 딕셔너리/세트]

# 문제1)
# 영어 문장을 입력 받아서 각 알파벳이 몇 번 나오는지 딕셔너리로 세고
# 많이 나온 순서대로 상위 3개를 출력하세요. (공백, 문장부호 제외 / 소문자로 통일)
# Better late than never, but never late is better.
# e 10, t 8, r 4

eng = input('문장입력:')
# eng = 'Better late than never, but never late is better.'
from collections import Counter
eng_r = [i for i in eng.lower() if i.isalpha() and eng.isascii()]
counts = Counter(eng_r)
print(dict(counts))

for i, count in counts.most_common(3):
    print(i,count)




# 문제2)
# maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
# - 평균 점수를 출력하세요.
# - 90점 이상인 과목만 딕셔너리 표현식으로 만들어 출력하세요.

maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
result = {}

avg = sum(maria.values()) / len(maria)
print(avg)

for i, v in maria.items():
    if v >=90:
        result[i] = v
print(result)


# 문제3)
# 두 사람의 관심사를 각각 콤마로 입력 받아서
# - 공통 관심사
# - 전체 관심사(중복 없이, 가나다 순 정렬)
# 를 출력하세요.

# 1번사람취미 : 등산, 사진, 등산, 캠핑
# 2번사람취미 : 캠핑, 낚시, 사진, 캠핑

man_1 = input('첫번째 사람 콤마로 구분:').split(',')
man_2 = input('첫번째 사람 콤마로 구분:').split(',')

man_1 = set(man_1)
man_2 = set(man_2)

print(man_1)
print(man_2)

print('공통:',man_1 & man_2)
print('전체:',sorted(man_1 | man_2))





# 문제4)
# 간단한 영단어장
# words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.

words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}

while True:
    eng = input('단어입력:')

    if eng == 'q':
        print(words)
        break

    if eng in words:
        print(words[eng])
    else:
        kor = input('뜻 입력:')
        words[eng] = kor
print(words)