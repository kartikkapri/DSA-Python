n = int(input())

arr = []

for i in range(n):
    value = int(input())
    arr.append((value, i))   # store value and original index

target = int(input())

arr.sort()

left = 0
right = n - 1

while left < right:
    total = arr[left][0] + arr[right][0]

    if total == target:
        print(arr[left][1], arr[right][1])
        break

    elif total < target:
        left += 1

    else:
        right -= 1