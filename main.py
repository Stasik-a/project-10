def digital_root(n):
    if n < 10:
        return n

    suma = 0
    for cifra in str(n):
        suma += int(cifra)

    return digital_root(suma)


number = int(input("Введіть число: "))
print("Цифровий корінь:", digital_root(number))343