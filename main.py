



def input_fio():
    """Функция запроса данных у пользователя"""

    day,month,year=True,True,True
    while  True :
        try:
            day = int(input('введите день рождения - '))
        except ValueError:
            print("Ошибка: введённое значение не является целым числом.")
            continue
        if 0<day<32:
            break
        else:
            print('Введенное число не может являтся днем рождения')

    while True :
        try:
            month = int(input('введите месяц рождения целым числом - '))
        except ValueError:
            print("Ошибка: введённое значение не является целым числом.")
            continue
        if 0< month <13:
            break
        else:
            print('Введенное число не может являтся месяцем рождения')

    while True :
        try:
            year= int(input('введите год рождения целым числом - '))
        except ValueError:
            print("Ошибка: введённое значение не является целым числом.")
            continue
        if 0 < year < 2027:
            if year < 1900:
                print(f'Вы родились в {year} году ??... сомнительно,но окэй')
            break
        else:
            print('Введенное число не может являтся годом рождения')


    return day,month,year


def den_nedeli(fio):
    """Функция определения какому дню недели соответствует данная дата"""
    from datetime import datetime
    day=datetime(*fio[::-1]).weekday()
    return ['понедельник','вторник','среда','четверг','пятница','суббота','воскресенье'][day]


def visokosnii_god(year):
    """Функция определения високосности года"""
    return '' if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 'не'


def user_years(fio):
    """Функция определения количества лет пользователю"""
    from datetime import datetime
    today = datetime.today()
    age = today.year - fio[0]
    if (today.month, today.day) < (fio[1], fio[2]):
        age -= 1
    return age

def tablo_is_dat(fio):
    """Функция вывода табло"""
    numbers= [[" *** ","*   *","*   *","*   *"," *** "],
                ["  *  "," **  ","  *  ","  *  "," *** "],
                [" *** ","    *"," *** ","*    "," *** "],
                [" *** ","    *"," *** ","    *"," *** "],
                ["*   *","*   *"," *** ","    *","    *"],
                [" *** ","*    "," *** ","    *"," *** "],
                [" *** ","*    "," *** ","*   *"," *** "],
                [" *** ","    *","   * ","  *  "," *   "],
                [" *** ","*   *"," *** ","*   *"," *** "],
                [" *** ","*   *"," *** ","    *"," *** "],
                ["     ","     ","     ","     ","     "]]

    for stolbes in range(5):
        line = ""
        # из вложенного списка меняем местами строки и столбцы
        for stroka in (''.join(str(i) for i in fio)):
                line += numbers[int(stroka)][stolbes] + "  "
        print(line.rstrip())


def main():
    """Кейс 3. Поочередно добавлял новые функции и далле запуск через main()"""
    mouth=['январь','февраль','март','апрель','май','июнь','июль','август','сентябрь','октябрь','ноябрь','декабрь']
    fio=input_fio()

    print(f'\033[1;32m{den_nedeli(fio).upper()} - день , в который вы родились\033[0m')
    print(f'\033[4;32mВаша дата рождения : {fio[0]} {'мая' if fio[1]==5
        else mouth[fio[1]-1][:-1]+'я'
        if mouth[fio[1]-1][-1]=='ь' else mouth[fio[1]-1]+'a' } {fio[2]} года\033[0m')

    print(f'{fio[2]} - это {visokosnii_god(fio[2])} високосный год')

    print(f'Вам {user_years(fio[::-1])}','годика' if user_years(fio[::-1])%10<5 else 'лет')

    tablo_is_dat(fio)
if __name__==main():
    main()