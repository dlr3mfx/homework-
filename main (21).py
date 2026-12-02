arr = [-5, -8, -2, -4, 5, 6, 5, 7, 8, 9,
       1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(arr)

s = 0
k = 0

for i in range(10):
    if arr[i] > 0:
        s = s + arr[i]
    else:
        k = k + 1

if k == 0:
    print("Сума:", s)
else:
    print("не всі елементи першої половин и >за 0")

x = int(input("введіть число для пошуку: "))

left = 10
right = 19
found = False

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == x:
        found = True
        break
    elif arr[mid] < x:
        left = mid + 1
    else:
        right = mid - 1

if found:
    print("найдено:", mid)
else:
    print("не знайдено")