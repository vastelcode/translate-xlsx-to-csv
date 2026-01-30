from core.input import Input
from core.manager import Manager


# главный компонент приложения

class App:

  def run(self):

    try:
     
     # собираем данные
     data = Input().run()

    # передаём в менеджер
     Manager(data['dir'],data['dir_2'],data['files']).translate()
    
    # выводим результат об успехе
     print('Работа программы успешно выполнена!')
    
    
    except KeyboardInterrupt:

      print('Работа программы аварийно завершена.')
    
    except Exception as exc:

      print(f'Произошла ошибка: {exc}')