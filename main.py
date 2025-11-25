class CustomArray:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height


array_width = int(input('Введите ширину массива: '))
array_heigth = int(input('Введите высоту массива: '))
array = CustomArray(width=array_width, height=array_heigth)