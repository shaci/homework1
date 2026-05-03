import re
import csv

FILE_NAME = "users.csv"

def printData(data, newline = False):
    finalMessage = ""
    if "result" in data and data["result"] == "success":
        finalMessage += "Результат: "
    if "result" in data and data["result"] == "error":
        finalMessage += "Ошибка: "
    if "message" in data:
        finalMessage = finalMessage + str(data["message"])
    else:
        finalMessage += "Результат: "
        if newline:
            finalMessage += "\n"
        finalMessage = finalMessage + str(data)
    print(finalMessage)

def checkCommand(command):
    if command not in allowedCommands:
        return "Неизвестная команда"
    return 0

def extractParams(parts):
    params = {}
    for param in parts:
        splitRes = param.split("=")
        if (len(splitRes) == 2):
            params[splitRes[0]] = splitRes[1]
    return params

# в принципе, от этих функций валидаторов можно было бы избавиться, но тогда надо усложнить структуру с информацией о полях
# а также делать более сложную обработку этой структуры, зато получилось бы более единообразно
def validateAdd(params):
    if ('name' not in params):
        return {"result": "error", "message":"Отсутствует параметр name"}
    if ('phone' not in params):
        return {"result": "error", "message":"Отсутствует параметр phone"}
    return {"result": "success"}

def validateUpdate(params):
    if ('id' not in params):
        return {"result": "error", "message":"Отсутствует параметр id"}
    if ('name' not in params and 'phone' not in params and 'comment' not in params):
        return {"result": "error", "message":"Необходимо, чтоы был хотя бы один параметр из списка: name, phone, comment"}
    return {"result": "success"}

def validateRemove(params):
    if ('id' not in params):
        return {"result": "error", "message":"Отсутствует параметр id"}
    return {"result": "success"}
    
def validateParams(commandName, params):
    fields = allowedCommands[commandName]
    result = {"result": "success"}
    if ("validate" in fields):
        result = fields["validate"](params)
    if (result["result"] == "error"):
        return result
    #for keyField in fields["fields"].keys():
    for keyField in params.keys():
        if "rules" in fields["fields"][keyField]:
            for rule in fields["fields"][keyField]["rules"]:
                if "number" in rule:
                    if not params[keyField].isdecimal():
                        result["result"] = "error"
                        result["message"] = rule["message"]
                        return result
                if "required" in rule:
                    if not params[keyField]:
                        result["result"] = "error"
                        result["message"] = rule["message"]
                        return result
                if "pattern" in rule:
                    if not re.match(rule["pattern"], params[keyField]):
                        result["result"] = "error"
                        result["message"] = rule["message"]
                        return result 
    return result


def extractCommandNameAndParams(command):
    commandName = None
    params = None
    # сначала вытащим комментарий, в случае, если он заключен в двойные кавычки, и если он у нас есть 
    # я не стал обрабатывать случай, когда сам комментарий содержит кавычки
    comment = re.findall(r'comment="([^"]*)"', command)
    # если комментарий был заключен в кавычки, удалим его из исходной строки
    command = re.sub(r'comment="[^"]*"', '', command)    
    parts = command.split()
    if (len(parts)):
        commandName = parts.pop(0)
    if commandName not in allowedCommands:
        return {"result": "error", "message":"Неизвестная команда"}  
    # если у нас был комментарий в кавычках, и мы его вырезали, запушим его обратно
    if len(comment):
        parts.append("comment="+comment[0])        
    params = extractParams(parts)
    result = validateParams(commandName, params)
    if result["result"] == "error":
        return result
    return {"result": "success", "message": commandName, "data": params}

def tryCreateFile():
    try:
        with open(FILE_NAME, 'x') as f:
            f.write('id,name,phone,comment\n')
    except FileExistsError:
        pass # Игнорируем ошибку, ничего не делаем   

def getId():
    id = 1
    with open(FILE_NAME, 'r', newline='', encoding='utf-8') as f:
        reader = csv.reader(f)        
        for row in reader:
            if row[0].isdecimal():
                if int(row[0]) > id:
                    id = int(row[0])  
        id = id + 1
    return id

def executeCommand(commandName, params):
    tryCreateFile()
    match commandName:
        case "show":
            with open(FILE_NAME, 'r') as file:
                content = file.read()
                printData(content, True)
        case "add":
            id = getId()
            with open(FILE_NAME, mode='a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([id, params["name"], params["phone"], params["comment"] if "comment" in params else ""])
            printData('запись добавлена, id записи: ' + str(id))
        case "remove":            
            isRemoved = False
            updated_rows = []
            with open(FILE_NAME, mode='r', newline='') as f:
                reader = csv.reader(f)
                header = next(reader)
                updated_rows.append(header)
                for row in reader:
                    if row[0] != params["id"]: 
                        updated_rows.append(row)   
                    else:    
                        isRemoved = True
            with open(FILE_NAME, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(updated_rows)
            if isRemoved:
                printData("Удалена строка с id: " + str(params["id"]))
            else:
                printData("Не удалось удалить строку, неизвестный id")                
        case "update":
            isUpdated = False
            updated_rows = []
            with open(FILE_NAME, mode='r', newline='') as f:
                reader = csv.reader(f)
                header = next(reader)
                updated_rows.append(header)
                for row in reader:
                    if row[0] != params["id"]: 
                        updated_rows.append(row)               
                    else:
                        isUpdated = True
                        updated = [params["id"]]
                        if "name" in params:
                            updated.append(params["name"])
                        else:
                            updated.append(row[1])
                        if "phone" in params:
                            updated.append(params["phone"])
                        else:
                            updated.append(row[2])
                        if "comment" in params:
                            updated.append(params["comment"])
                        else:
                            updated.append(row[3])
                        updated_rows.append(updated)
            with open(FILE_NAME, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(updated_rows)
            if isUpdated:
                printData("Обновлена строка с id: " + str(params["id"]))
            else:
                printData("Не удалось обновить строку, неизвестный id")
        case "find":
            with open(FILE_NAME, mode='r', newline='') as f:
                reader = csv.reader(f)
                searchResult = []
                for row in reader:
                    shouldAppend = False
                    if "search" in params:
                        for param in row:
                            if params["search"] in param:
                                shouldAppend = True
                    if "name" in params:
                        if params["name"] in row[1]:
                            shouldAppend = True          
                        else:
                            shouldAppend = False
                    if "phone" in params:
                        if params["phone"] in row[2]:
                            shouldAppend = True
                        else:
                            shouldAppend = False
                    if "comment" in params:
                        if params["comment"] in row[3]:
                            shouldAppend = True
                        else:
                            shouldAppend = False
                    if shouldAppend:
                        searchResult.append(row)
                uniqueSearcResult = []
                for sublist in searchResult:
                    if sublist not in uniqueSearcResult:
                        uniqueSearcResult.append(sublist)
                displaySearch = ''
                for item in uniqueSearcResult:
                    displaySearch += ' '.join(item)
                    displaySearch += '\n'
                printData(displaySearch, True)    
        case "exit":
            pass        
        case _:
            printData("Неизвестная комманда") # по идее мы сюда не должны попадать никогда

print("Добро пожаловать в Телефонный справочник\n")
print("Список доступных комманд:\n")

helpText = '''
show - отобразить справочник
add <name=имя> <phone=телефон> [<comment=комментарий>] - добавить контакт в справочник, 
  в результате добавления возвращается id вновь добавленной записи.   
remove <id> - удалить запись из справочника.
update <id> <название поля=значение поля> [<название поля=значение поля> [<название поля=значение поля>]] - обновить запись по определенному id. 
find <search=значение поля> <название поля=значение поля> [<название поля=значение поля> [<название поля=значение поля>]] - поиск записи по всем полям, или по одному полю, если указано само поле. Аргумент search ищет по всем полям. Поиск можно уточнять по конкретному полю, или по нескольким полям.
exit - выйти из программы
''' 

print(helpText)

command = ''

allowedCommands = {
    "show": {},
    # "next": {}, 
    # "prev": {}, 
    "add": {
        "validate": validateAdd,
        "fields": {
            "name": {
                "rules": (
                    {"required": True, "message": "Поле name не должно быть пустым"},
                )
            },
            "phone": {
                "rules": (
                    {"required": True, "message": "Поле phone не должно быть пустым"},
                    {
                        "pattern": r'^(\+7|8)\s?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}$', 
                        "message": "Поле phone должно совпадать с форматом российского номера (11 цифр, +7 или 8)"
                    },
                ),
            },
            "comment": {}
        }
    },
    "remove": {
        "validate": validateRemove,
        "fields": {
            "id": {
                "rules": (
                    {"number": True, "message": "Поле id должно быть числовым"},
                )
            }
        }
    },
    "update": {
        "validate": validateUpdate,
        "fields": {
            "id": {
                "rules": (
                    {"number": True, "message": "Поле id должно быть числовым"},
                )
            },
            "name": {
                "rules": (
                    {"required": True, "message": "Поле name не должно быть пустым"},
                )
            },
            "phone": {
                "rules": (
                    {"required": True, "message": "Поле phone не должно быть пустым"},
                    {
                        "pattern": r'^(\+7|8)\s?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}$', 
                        "message": "Поле phone должно совпадать с форматом российского номера (11 цифр, +7 или 8)"
                    },
                ),
            },
            "comment": {}
        }
    }, 
    "find": {
        "fields": {
            "search": {},
            "id": {},
            "name": {},
            "phone": {},
            "comment": {}
        }
    },
    "exit": {}, 
    # "help": {}
}

while command != 'exit':
    command = input()
    data = extractCommandNameAndParams(command)
    if data["result"] == "success":
        executeCommand(data["message"], data["data"])
    else:
        printData(data)




    