import os

# функция для получения всех excel-файлов
def get_excel_files(path_dir: str) -> list[str]:

  # получаем содержимое
  all = os.listdir(path_dir)

  # фильтрация

  # инициализируем список
  files = []

  for path in all:

    # если не файл, то пропускаем
    if not os.path.isfile(os.path.join(path_dir,path)):

      continue


    # сверяем расширение
    _, extension = os.path.splitext(path)

    if extension == '.xlsx':

      files.append(path)
  
  return files



