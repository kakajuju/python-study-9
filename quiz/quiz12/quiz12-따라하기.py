# [파이썬 퀴즈12 - 회문 판별, N-gram]


# 문제1) 회문 판별
# 단어를 입력 받아서 회문(거꾸로 읽어도 같은 단어)인지 True / False 로 출력하세요.
# 예) level → True, hello → False
# - 방법1 : 반복문으로 앞뒤 글자 비교
# - 방법2 : 슬라이스로 뒤집어서 비교

word11 = 'refer'
word12 = 'river'



# 방법1
# 0 1 2 3 4 
# r e f e r

# 0 == 4
# 1 == 3

cycle = len(word11) // 2
print(cycle)
is_pd = True
for i in range(cycle):
    if word11[i] != word11[len(word11) -i -1]:
        is_pd = False
        break
print(word11, is_pd)

word13 = 'abcdcba'

cycle3 = len(word13) // 2
print(cycle3)
is_pd = True
for i in range(cycle3):
    if word13[i] != word13[ -1 - i]:
        is_pd = False
        break
print(word13, is_pd)




# 방법2
print(word11)
print(word11[0:4])
print(word11[::-1])
print(word12[::-1])

print(word11 == word11[::-1])   #True
print(word12 == word12[::-1])   #False


# +옵션) 문장 회문 : 공백과 대소문자를 무시하고 판별
# 예) 'Was it a car or a cat I saw' → True

word4 = 'Was it a car or a cat I saw'
word4 = word4.lower().replace(' ', '')
print(word4)
print(word4 == word4[::-1])   #True





# 문제2) 2-gram
# 문자열 'Hello' 를 2글자씩 묶어 출력하세요.
# He
# el
# ll
# lo
'''
word2 = 'Hello'
print(word2[0],word2[1], sep='')
print(word2[1],word2[2], sep='')
print(word2[2],word2[3], sep='')
print(word2[3],word2[4], sep='')

print(word2[0:2])
print(word2[1:3])
print(word2[2:4])
print(word2[3:5])

for i in range(len(word2)-1):
    print(word2[i:i+2])


word2 = 'HiHello'

for i in range(len(word2)-1):
    print(word2[i], word2[i+1], sep='')
'''

# 문제3) 단어 N-gram
# 문장과 숫자 n 을 입력 받아서 단어 단위 n-gram 을 출력하세요.
# 입력 예) this is python script / 3
# 출력 예)
# this is python
# is python script
'''
# input3 = 'this is python script / 3'
input3 = 'this is python script nice great good/ 4'
input_s = input3.split(' / ')
print(input_s)  #.strip()

words = input_s[0].split()
n = int(input_s[1])

print(words, n)
'''
# 1.
# for i in range(len(words) - n + 1):
#     for j in range(n):
#         print(words[i+j], end=' ')
#     print()
# 2.
# for i in range(len(words) - n + 1):
#     print(' '.join(words[i:i+n]))



# ['this', 'is', 'python', 'script']
#    0      1       2         
#           1       2         3
#                   2         3
# 4개     3개   1까지      전체길이4 - n:3   = 1     range(0, 1(+1))




# 문제4) 파일에서 회문만 골라내기
# words.txt 파일에 단어를 한 줄에 하나씩 저장한 뒤
# 파일을 읽어서 회문인 단어만 출력하세요.

# words.txt 파일은 아래 코드를 실행하여 생성하세요.
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')

# 파일 읽기
# 줄단위 단어단위로 회문 비교 ::-1
print('-'*30)
with open('words.txt', 'r', encoding='utf-8') as f:
    for line in f:  #한줄씩 반복
        # print(line.strip())
        word = line.strip()  #줄바꿈 제거
        if word == word[::-1]:
            #회문 확인
            print(word)