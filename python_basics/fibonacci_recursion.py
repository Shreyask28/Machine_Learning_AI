
# count = 2

# def fibonacci(prev1, prev2):
#     global count
#     if count <= 19:
#         newFibo = prev1 + prev2
#         print(newFibo)
#         prev2 = prev1
#         prev1 = newFibo
#         count += 1
#         fibonacci(prev1, prev2)


# fibonacci(1,0)

# another method of solving fibonacci using recursion 
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        fibonacci1 = fibonacci(n - 1) + fibonacci(n - 2)
    return fibonacci1


fibonacci_ans = fibonacci(10)
print(fibonacci_ans)
    