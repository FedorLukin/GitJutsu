import numpy as np


class CustomArray:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height

    def create_array(self, elements=None):
        if elements:
            self.array = np.array(
                elements,
                dtype=np.int32
            ).reshape(
                self.height,
                self.width
            )
        else:
            self.array = np.random.randint(
                0,
                100,
                size=(self.height, self.width)
            )


def prepare_elements(rows_num: int, cols_num: int) -> list[list[int],]:
    array_elements = []
    for r in range(rows_num):
        for c in range(cols_num):
            while True:
                num = input(f'Введите элемент [{r}|{c}]: ')
                if not num.isdigit():
                    print(INVALID_FORMAT)
                    continue
                array_elements.append(int(num))
                break
    return array_elements


def display_array(array: list):
    print('массив:\n' + '—' * (len(array[0]) * 5 + 1))
    for row in array:
        print('|', end='')
        for element in row:
            print(f' {element}'.ljust(4), end='|')
        print('\n' + '—' * (len(row) * 5 + 1))


INVALID_FORMAT = '-' * 16 + '\nНеверный формат!\n' + '-' * 16
array = None

while True:
    if not array:
        array_width = input('Введите ширину массива: ')
        array_heigth = input('Введите высоту массива: ')
        if not (array_width.isdigit() and array_heigth.isdigit()):
            print(INVALID_FORMAT)
            continue
        array = CustomArray(
            width=int(array_width),
            height=int(array_heigth)
        )
    creation_mode = input('Создание массива:\n1 - вручную\n'
                          '2 - автоматически\n3 - назад\n')
    match creation_mode:
        case '1':
            array_elements = prepare_elements(
                rows_num=int(array_width),
                cols_num=int(array_heigth)
            )
            array.create_array(elements=array_elements)
            display_array(array.array)
        case '2':
            array.create_array()
            display_array(array.array)
        case '3':
            array = None
            continue
        case _:
            print(INVALID_FORMAT)
