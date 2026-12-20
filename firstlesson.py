
# * Блок 1 общая логика
# %% Блок 1
print ('Hello, world!')
print(100)
print(10+5)

# переменные
student_name = 'Anna'
age = 20
average_score = 85.5
print (student_name, age, average_score)

# изменение переменной
x = 10
x = 20
print(x)

a, b, c = 10, 20, 30
print(a,b,c)

a = a + 5
print(a)

avtomat_po_osintu = True
print(type(avtomat_po_osintu))

# изменение типов переменных
print(int('25'))
print(float('3.14'))
print(str(100))


# %% Блок 2
print(10 + 3)   # Сложение
print(10 - 3)   # Вычитание
print(10 * 3)   # Умножение
print(10 / 4)   # Деление
print(17 // 5)  # Деление с округлением вниз
print(17 % 5)   # Остаток
print(10 ** 2)  # Степень

balance = 4000
balance += 500
print(balance)

balance -= 200
balance *= 2
balance /= 2

# %% Простые функции

print(abs(-5))
print(round(4.571529587985, 2))
print(min(2,3,-1))
print(max(2,3,-1))

# %% Блок 4
# ! Ф-стринг
abrikos = 500
cola = 100

print('Абрикосов:', abrikos, '\nКол:', cola)
print(f'Абрикосов: {abrikos-300}, \nКола: {cola-67+100}')
# %%
# * Листы
scores = [100, 'Серега', 90, 100, 250, 300, 40]
empty = []
print('Евгений' in scores)
print(scores[1:3])
ocenka = 67
scores.append(ocenka)
print(scores)
scores.remove(67)
print(scores)
# %%

fio = [['Kirill', 'Adam'], ['Sergeevich', 'Kirillovich']]
print(fio[0][1])
# %% Кортежи
limusin = (1,2,3)
limusin.remove(3)
# %%
slovari = {'name': 'Anna',
           'surname': 'Hohlova'}
slovari['name'] = 'Bebranna'
print(slovari['name'])
# %%
attendance = ['Алиса', 'Михаил', 'Соня', 'Антон']

# for i in attendance:
#     print(i)

abrikos = 0
while abrikos < 100:
    abrikos += 2
    print(abrikos)


# %% elochka
# ! Делаем елку

height = input('Введите высоту елочки')

for i in range(height):
    spaces = ' ' * (height - i - 1)
    stars = '*' * (i*2+1)
    print(spaces+stars)



