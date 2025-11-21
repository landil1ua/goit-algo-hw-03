"""Скрипт для рекурсивного копіювання файлів з вихідної директорії
до цільової, сортуючи їх за розширенням файлу.

Приклад використання:
    python task1.py --src ./src_dir --dest ./dest_dir
"""

import argparse
import shutil
import sys
import pathlib


def parse_input():
    """Отримує аргументи вхідної та цільової директорій"""
    parser = argparse.ArgumentParser()
    parser.add_argument('--src', required=True, type=str,
                        help='Шлях до вихідної директорії')
    parser.add_argument('--dest', required=False, type=str,
                        default='./dist',
                        help='Шлях до цільової директорії')
    return parser.parse_args()


def copy_file(src_path, dest_dir):
    """Копіює один файл до цільової директорії, сортуючи за розширенням.

    Args:
        src_path: Шлях до файлу для копіювання
        dest_dir: Шлях до цільової директорії
    """
    src_path = pathlib.Path(src_path)
    dest_dir = pathlib.Path(dest_dir)

    # Перевіряємо, чи є це файл
    if not src_path.is_file():
        print(f'Skip non-file: {src_path}')
        return

    # Витягуємо розширення файлу або встановлюємо за замовчуванням
    extension = src_path.suffix.lower().lstrip('.') or 'no_extension'
    copy_dir = dest_dir / extension

    try:
        # Створюємо поддиректорію для розширення
        copy_dir.mkdir(parents=True, exist_ok=True)
        # Копіюємо файл з збереженням метаданих
        shutil.copy2(src_path, copy_dir)
    except PermissionError as e:
        print(f'{src_path} permission denied: {e}')
    except FileNotFoundError as e:
        print(f'{src_path} not found: {e}')
    except Exception as e:
        print(f'Error copying {src_path}: {e}')


def recursive_walk(src_dir, dest_dir):
    """Рекурсивно проходить по директорії та копіює файли.

    Args:
        src_dir: Вихідна директорія для сканування
        dest_dir: Цільова директорія для копіювання
    """
    src_dir = pathlib.Path(src_dir)
    dest_dir = pathlib.Path(dest_dir)

    # Перевіряємо існування вихідної директорії
    if not src_dir.exists():
        print(f'No directory: {src_dir}')
        return
    if not src_dir.is_dir():
        print(f'Not a directory: {src_dir}')
        return

    # Перевіряємо, щоб уникнути нескінченної рекурсії
    # якщо цільова директорія знаходиться всередині вихідної або навпаки
    src_resolved = src_dir.resolve()
    dest_resolved = dest_dir.resolve()

    if dest_resolved == src_resolved:
        print(f'Dest and source are the same: {src_dir}')
        return
    if dest_resolved in src_resolved.parents:
        print(f'Dest is inside source. Skip: {src_dir}')
        return
    if src_resolved in dest_resolved.parents:
        print(f'Source is inside dest. Skip: {src_dir}')
        return

    try:
        # Проходимо по усім елементам у директорії
        for path in src_dir.iterdir():
            if path.is_dir():
                # Рекурсивно обробляємо поддиректорії
                recursive_walk(path, dest_dir)
            else:
                # Копіюємо файли
                copy_file(path, dest_dir)
    except PermissionError as e:
        print(f'No permission to read {src_dir}: {e}')
    except Exception as e:
        print(f'Error walking {src_dir}: {e}')


if __name__ == '__main__':
    # Парсимо аргументи командного рядка
    args = parse_input()
    src_path = pathlib.Path(args.src).resolve()
    dest_path = pathlib.Path(args.dest).resolve()

    # Перевіряємо, що вихідна директорія існує та є директорією
    if not src_path.exists():
        print('Source not found')
        sys.exit(1)
    if not src_path.is_dir():
        print('Source is not a directory')
        sys.exit(1)

    # Створюємо цільову директорію, якщо вона не існує
    dest_path.mkdir(parents=True, exist_ok=True)
    # Запускаємо рекурсивне копіювання файлів
    recursive_walk(src_path, dest_path)
