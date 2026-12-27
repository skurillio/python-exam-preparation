import pandas as pd
# %% 
s = pd.Series([10, 20, 30, 40])
print(s)

# %% 
import pandas as pd
s1 = pd.Series([10, 20, 30, 40], index=['Десять', 'Двадцать', 'Тридцать', 'Сорок'])
print(s1)
# %%
data = {
    "Afghanistan": 62.941,
    "Albania": 79.467,
    "Algeria": 75.682
}

s = pd.Series(data)
# print(s.index)
# print(s.values)
# print(s.dtype)
# print(s.shape)
#print(s.size)
# print(s.loc["Albania"])  
# print(s.iloc[1])        
print(s.min())

# ! Series DZ
#* Создайте Series с названиями пяти стран в качестве индексов и их продолжительностью жизни в качестве значений.
#* - Выведите все индексы и значения.
#* - Получите значение для одной страны по её названию.
#* - Найдите среднее, минимальное и максимальное значения.

# %% dataframe
data = {
     "country": ["Afghanistan", "Albania", "Algeria"],
     "gdp_per_capita": [496.603, 6069.439, 4468.453],
     "life_exp": [62.941, 79.467, 75.682]
}
# data = [
#     {"country": "Afghanistan", "life_exp": 62.941},
#     {"country": "Albania", "life_exp": 79.467},
#     {"country": "Algeria", "life_exp": 75.682}
# ]


df = pd.DataFrame(data)

print(df)
print(df.index)
print(df.columns)
print(df.shape)
print(df.dtypes) 
# %% dataframe 2
df = pd.read_csv('countries_2019.csv')
# print(df)
# print(df.head(5))
# print(df.tail(5)) 
# print(df.shape)
print(df.sample(3, random_state=67))

# ! Base df DZ
#* - Выведите первые 10 и последние 3 строки.
#* - Выведите 5 случайных наблюдений.
#* - Определите количество строк и столбцов.
#* - Определите, какие столбцы содержат числовые, а какие текстовые данные.
# %% vibor stolbikov/strok

# print(df[['country', 'iso3']])

# print(df.loc[0:4, ['country', 'income_group']])

print(df.iloc[120:126, 0:3])


# ! loc/iloc DZ
#* 1. Выведите столбец population.
#* 2. Выведите столбцы country, region и life_exp.
#* 3. Получите название десятой страны с помощью iloc.
#* 4. Выведите первые 10 строк столбцов country и gdp_per_capita с помощью loc.
#* 5. Выведите последние 5 строк с помощью iloc.

# %% filtratia
# print(df[df['life_exp'] > 80]['life_exp']) #.loc[:,'life_exp'])

# И = &
# ИЛИ = | 
# result = df[
#     (df["gdp_per_capita"] > 20000) 
#     | (df["life_exp"] > 80)]

# print(result)

# print(df[df["region"] != "Europe & Central Asia"])

# result = df[df["income_group"].isin([
#     "High income",
#     "Upper middle income"
# ])]


result = df.loc[
    df["life_exp"] > 80,
    ["country", "life_exp"]
]

print(result)
#! Filtration DZ
#* Найдите:
#! В каждом случае выведите только необходимые для задачи столбцы (cтрана/код + нужный столбик(и)).
#* - Все страны с населением больше 100 миллионов человек.
#* - Все страны с продолжительностью жизни меньше 65 лет.
#* - Страны с ВВП на душу населения больше 30 000 и продолжительностью жизни больше 80 лет.
#* - Все страны региона Europe & Central Asia с высоким уровнем дохода.



# %% sortirovka
# print(df.sort_index(ascending=False))
# print(df.sort_values('gdp_per_capita', ascending=False)['gdp_per_capita'])

print(df.sort_values(
    ["region", "gdp_per_capita"],
    ascending=[True, False]
).head(3))
# %% pokazateli

print(df["life_exp"].mean())
print(df["life_exp"].median())

print(df["population"].sum())

print(df["gdp_per_capita"].min())
print(df["gdp_per_capita"].max())
print('**' * 60)
print(df['country'].count())

#! Sort DZ
#* Выведите:
#* - 10 стран с наибольшим населением.
#* - 5 стран с наименьшим ВВП на душу населения.
#* - 10 стран с наибольшей продолжительностью жизни.
#* - Страны региона Europe & Central Asia, отсортированные по убыванию ВВП на душу населения.