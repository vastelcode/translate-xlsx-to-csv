import openpyxl, os, csv

# модуль с основной логикой
class Manager:

  def __init__(self, dir: str,dir_2: str,files: list[str], paste_None: bool = False):
    
    self.files = files
    self.dir_index = dir
    self.dir_result = dir_2
    self.paste_None = paste_None
  
  def translate(self):

    # проходимся по каждому файлу
    for file in self.files:

      # получаем имя файла
      name, _ = os.path.splitext(file)

      # формируем имя выходного файла
      file_result_name = os.path.join(self.dir_result,f'{name}.csv')

      # открываем файл
      file_result = open(file_result_name,'w+')

      # создаём writer
      writer = csv.writer(file_result)

      # перерабатываем имя файла
      file = os.path.join(self.dir_index,file)

      # создаём рабочую книгу
      wb = openpyxl.load_workbook(file)

      # получаем активный лист
      sheet = wb.active

      # проходимся по каждой строке листа
      for row in sheet.iter_rows(values_only=True):

        if not self.paste_None:
         
         # инициализация новой строки
         row_csv = []

          # проходимся по каждому столбцу
         for column in row:

            # проверка на None
            if bool(column):

              row_csv.append(column)
         
         writer.writerow(row_csv)

         continue
        
        # записываем строку в csv-файл
        writer.writerow(row)
      
      # закрываем файл
      file_result.close()


