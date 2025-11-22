# Problem-3: With a single integer as the input, generate the following until
# a = x [series of numbers as shown in below examples]

#Output: (examples)
#    1) input a = 1, then output : 1
#   2) input a = 2, then output : 1
#   3) input a = 3, then output : 1, 3, 5
#   4) input a = 4, then output : 1, 3, 5
#   5) input a = 5, then output : 1, 3, 5, 7, 9
#   6) input a = 6, then output : 1, 3, 5, 7, 9
#   .
#   .
#   7) input a = x, then output : 1, 3, 5, 7, .......


def series_generate(a):
    if a % 2 == 0:
        a -= 1
    num = 1
    result = []
    for _ in range(a):
        result.append(num)
        num +=2
    return result

a = int(input("Enter a number:"))
print(series_generate(a))