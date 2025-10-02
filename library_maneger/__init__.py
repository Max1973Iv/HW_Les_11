
#
''' **Файл `__init__.py`**
   - В корневом пакете `library_manager`:
     - Импортируйте основные компоненты пакета (`Library`, `generate_report`).
     - Определите `__all__` для управления экспортом.
'''
print("Инициализация пакета library_manager")
__all__ = ["Library", "generate_report"]
# импортируем основные компоненты пакета
from library_maneger.catalog import Library
from library_maneger.report import generate_report
import library_maneger.utils
#