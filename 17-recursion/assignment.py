#ques1
def message_n(message, n):
    if n == 0:
        return
    print(message)
    message_n(message, n - 1)
message_n("Hello", 3)

#ques2
def even_num(n):
    if n < 2:
        return
    even_num(n - 2)
    print(n, end=" ")
even_num(10)

#ques3
def odd_sum(n):
    if n <= 0:
        return 0
    if n % 2 == 0:
        return odd_sum(n - 1)
    return n + odd_sum(n - 2)
print(odd_sum(7))

#ques4
def count_digit(number, target):
    if number == 0:
        return 0
    if number % 10 == target:
        return 1 + count_digit(number // 10, target)
    return count_digit(number // 10, target)
print(count_digit(52525, 5))

#ques5
def product_digits(n):
    if n < 10:
        return n
    return n % 10 * product_digits(n // 10)
print(product_digits(234))

#ques6
def first_digit(n):
    if n < 10:
        return n
    return first_digit(n // 10)
print(first_digit(5837))

#ques7
def contains_digit(number, target):
    if number == 0:
        return False
    if number % 10 == target:
        return True
    return contains_digit(number // 10, target)
print(contains_digit(4826, 8))

#ques8
def string_length(S):
    if S == "":
        return 0
    return 1 + string_length(S[1:])
print(string_length("coding"))

#ques9
def count_vowels(S):
    if S == "":
        return 0
    if S[0] in "aeiou":
        return 1 + count_vowels(S[1:])
    return count_vowels(S[1:])
print(count_vowels("education"))

#ques10
def palindrome(S):
    def check(S, i):
        if i >= string_length(S) // 2:
            return True
        if S[i] != S[string_length(S) - 1 - i]:
            return False
        return check(S, i + 1)
    return check(S, 0)
print(palindrome("level"))