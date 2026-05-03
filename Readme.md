Пример работы программы:

> python main.py

Добро пожаловать в Телефонный справочник

Список доступных комманд:


**show** - отобразить справочник  
**add <name=имя> <phone=телефон> [<comment=комментарий>]** - добавить контакт в справочник,  
  в результате добавления возвращается id вновь добавленной записи.  
**remove <id>** - удалить запись из справочника.  
**update <id> <название поля=значение поля> [<название поля=значение поля> [<название поля=значение поля>]]** - обновить запись по определенному id.  
**find <search=значение поля> <название поля=значение поля> [<название поля=значение поля> [<название поля=значение поля>]]** - поиск записи по всем полям, или по одному полю, если указано само поле. Аргумент search ищет по всем полям. Поиск можно уточнять по конкретному полю, или по нескольким полям.  
**exit** - выйти из программы  

```
show  
Результат:  
id,name,phone,comment  
2,kolobo2k,89052223524,kodekoed  
3,dewdwe,89054354455,krofkro  
6,kolobo2k,89052223524,  
7,kozom,+78936748574,zzzz  
8,Obbaba,89054763524,Yo! yo yo  
9,Obbaba,89054763524,mko  
10,koedkode,89043828211,  
11,myName,89057865434,  
12,John,89038764539,ololo  
13,Petya,89023467564,  

myOwnCommand  
Ошибка: Неизвестная команда  
add  
Ошибка: Отсутствует параметр name  
add name=  
Ошибка: Отсутствует параметр phone  
add name= phone=  
Ошибка: Поле name не должно быть пустым  
add name=Ivan phone=  
Ошибка: Поле phone не должно быть пустым  
add name=Ivan phone=834093  
Ошибка: Поле phone должно совпадать с форматом российского номера (11 цифр, +7 или 8)  
add name=Ivan phone=83409329089  
Результат: запись добавлена, id записи: 14  
show  
Результат:  
id,name,phone,comment  
2,kolobo2k,89052223524,kodekoed  
3,dewdwe,89054354455,krofkro  
6,kolobo2k,89052223524,  
7,kozom,+78936748574,zzzz  
8,Obbaba,89054763524,Yo! yo yo  
9,Obbaba,89054763524,mko  
10,koedkode,89043828211,  
11,myName,89057865434,  
12,John,89038764539,ololo  
13,Petya,89023467564,  
14,Ivan,83409329089,  

remove  
Ошибка: Отсутствует параметр id  
remove id=99000  
Результат: Не удалось удалить строку, неизвестный id  
remove id=6  
Результат: Удалена строка с id: 6  
show  
Результат:  
id,name,phone,comment  
2,kolobo2k,89052223524,kodekoed  
3,dewdwe,89054354455,krofkro  
7,kozom,+78936748574,zzzz  
8,Obbaba,89054763524,Yo! yo yo  
9,Obbaba,89054763524,mko  
10,koedkode,89043828211,  
11,myName,89057865434,  
12,John,89038764539,ololo  
13,Petya,89023467564,  
14,Ivan,83409329089,  

update  
Ошибка: Отсутствует параметр id  
update id=11  
Ошибка: Необходимо, чтоы был хотя бы один параметр из списка: name, phone, comment  
update id=11 name=noMyname comment="Super comment"  
Результат: Обновлена строка с id: 11  
show  
Результат:  
id,name,phone,comment  
2,kolobo2k,89052223524,kodekoed  
3,dewdwe,89054354455,krofkro  
7,kozom,+78936748574,zzzz  
8,Obbaba,89054763524,Yo! yo yo  
9,Obbaba,89054763524,mko  
10,koedkode,89043828211,  
11,noMyname,89057865434,Super comment  
12,John,89038764539,ololo  
13,Petya,89023467564,  
14,Ivan,83409329089,  

find search=Obbab  
Результат:  
8 Obbaba 89054763524 Yo! yo yo  
9 Obbaba 89054763524 mko  

find search=Obbab comment=mk  
Результат:  
9 Obbaba 89054763524 mko  

exit  
```