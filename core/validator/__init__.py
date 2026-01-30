import os

# модуль для валидации значений
class Validator:

  def validate_dir(self,dir_path: str) -> bool:

    if not os.path.isdir(dir_path):

      print(f'{dir_path} не является ')
      return False
    
    return True

validator = Validator()