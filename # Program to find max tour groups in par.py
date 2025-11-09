# Program to find max tour groups in park at same time

t = int(input())  # number of test cases
for _ in range(t):
    n = int(input())  # number of entries
    a = list(map(int, input().split()))  # entryHabitat
    b = list(map(int, input().split()))  # exitHabitat

    a.sort()
    b.sort()

    i = j = 0
    c = 0
    m = 0

    while i < n and j < n:
        if a[i] < b[j]:
            c += 1
            if c > m:
                m = c
            i += 1
        else:
            c -= 1
            j += 1

    print(m)
