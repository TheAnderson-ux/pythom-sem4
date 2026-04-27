# ORDENAMIENTO CELECCION

cubo = [1,8,5,3,9,4,2]
cb = len(cubo)
for j in range(cb - 1):
    iMin = j
    for i in range(j + 1, cb):
        if cubo[i] < cubo[iMin]:
            iMin = i
    if iMin != j:
        cubo[j], cubo[iMin] = cubo[iMin], cubo[j]

print(cubo)


# ORDENAMIENTO BURBUJA
cubo = [2,8,5,3,9,4,1]

for i in range (len(cubo)):
    for j in range(0, len(cubo) -i -1):
        if cubo[j] > cubo[j + 1]:
            cb = cubo[j] 
            cubo[j] = cubo[j+1]
            cubo[j+1] = cb 
print (cubo)



# ORDENAMIENTO POR INSECION
num_cubitos = [2,8,5,3,9,4]

for i in range(1, len(num_cubitos)):
    num_cb = num_cubitos[i]
    j= i - 1

    while j >= 0 and num_cb < num_cubitos[j]:
        num_cubitos [j + 1] = num_cubitos[j]
        j = j-1
    num_cubitos[j  +1] = num_cb
print(num_cubitos)