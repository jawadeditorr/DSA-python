def fib_memorization(dp,n):
    if dp[n]!=-1:
        return dp[n]
    if n<=1:
        dp[n] = n
        return dp[n]

    dp[n] = fib_memorization(dp,n-1) + fib_memorization(dp,n-2)
    return dp[n]

n = 100
dp = [-1]*(n+1)
print(fib_memorization(dp,n))