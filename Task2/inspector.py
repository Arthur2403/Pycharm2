import os
import sys
import utilities

print("Тип sys.path:", type(sys.path))
print("Вміст sys.path:")
for idx, path in enumerate(sys.path):
    print(f"  [{idx}] {path}")

current_dir = os.path.abspath(os.path.dirname(__file__))
print(f"\nПоточна директорія проєкту: {current_dir}")
print(f"Чи є поточна директорія у sys.path? {current_dir in sys.path or '' in sys.path}")
print(f"Чи є 'utilities' у sys.modules? {'utilities' in sys.modules}")

print("\nСпроба імпорту 'helper' до модифікації sys.path:")
try:
    import extra_libs.helper as helper
    helper.say_hello()
except ModuleNotFoundError as exc:
    print(f"Спіймано очікувану помилку: ModuleNotFoundError ({exc})")

extra_path = os.path.abspath("extra_libs")
sys.path.append(extra_path)

import extra_libs.helper as helper
helper.say_hello()
print(f"Чи є 'helper' у sys.modules після імпорту? {'helper' in sys.modules}")