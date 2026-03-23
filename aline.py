import pygame

class Aline(pygame.sprite.Sprite): #Создаем класс, который будет ответственнен за поведение одного пришельца

    def __init__(self, screen): #Задаем начальную позицию на экране, т.е. выводим пришельца на экран
        super(Aline, self).__init__() #Подтягиваем из его же родительского класса, который вверху
        self.screen = screen
        self.image = pygame.image.load("images/Alien.png")
        self.rect = self.image.get_rect() #Теперь создадим прямоугольник
        self.rect.x = self.rect.width#и поместим наше изображение в левую верхнюю часть экрана
        self.rect.y = self.rect.height
        self.x = float(self.rect.x) #Для плавного движения Float
        self.y = float(self.rect.y)

    def draw(self):
        #Вывод пришельца на экран
        self.screen.blit(self.image, self.rect)

    def update(self): #Перемещает пришельцев
        self.y += 0.1
        self.rect.y = self.y