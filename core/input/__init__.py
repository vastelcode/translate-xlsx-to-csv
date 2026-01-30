from core.validator import validator
from core.helpers import get_excel_files

# модуль для сбора данных
class Input:

  def run(self):

    while True:

      # запрашиваем у пользователя директорию
      dir = input('Введите путь до директории, где лежат xlsx-файлы: ')

      # валидация
      if not validator.validate_dir(dir):

        continue

      # получаем список excel-файлов
      files = get_excel_files(dir)

      # запрашиваем у пользователя ещё одну директорию
      dir_2 = input('Введите путь до директори, где хотите видеть csv-файлы: ')

      # валидация
      if not validator.validate_dir(dir_2):

        continue

      # возвращаем результат
      return { 
        'dir': dir, 
        'dir_2': dir_2, 
        'files':files 
      } 