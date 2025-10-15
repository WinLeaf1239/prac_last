import numpy as np
import pandas as pd
import random

r = {} #Создали ячейку памяти и это словарь. Но пока он пустой

for i in range(1,10):
    name = input('Введите имя ')
    sname = input('Введите фамилию ')
    pname = input('Введите отчество ')
    data = input('Введите дату рождения ')
    id = random.randint(1000,9999)
    
    dict = {'Имя' : name , 'Фамилия' : sname  , 'Отчество' : pname  , 'Дата рождения' : data }
    
    r.update({id:dict}) #А теперь мы знаем куда пихать этот апдейт, т.к у нас есть свободная ячейка

print(r)