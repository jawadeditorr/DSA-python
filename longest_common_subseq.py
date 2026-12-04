s1 = "aacf"
s2 = "abcdef"

def LCS(s1,s2):
    n = len(s1)
    m = len(s2)

    tab = [[0]*(m+1) for i in range(n+1)]
    
    for i in range(1,n+1):
        for j in range(1,m+1):
            if s1[i-1] == s2[j-1]:
                tab[i][j] = tab[i-1][j-1]+1
            else:
                a1 = tab[i-1][j]
                a2 = tab[i][j-1]
                max_num = max(a1,a2)
                tab[i][j] = max_num

    return tab

matrix = LCS(s1,s2)
print(matrix)
print(matrix[4][6])