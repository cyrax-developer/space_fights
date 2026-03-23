import pygame
from pygame.sprite import Sprite

class Gun(Sprite):

    def __init__(self, screen):
        #Инициализация пушки
        super(Gun, self).__init__()
        self.screen = screen
        self.image = pygame.image.load("images/pixil-frame-0.png") #Загружаем картинку пушки на экран
        #Далее мы должны получить поверхность нашего экрана и поверхность нашей картинки, чтобы потом отрисовать
        #Pygame представляет что все игровые объекты это прямоугольник, поэтому будем легко обращаться к координатам этих прямоугольников
        self.rect = self.image.get_rect()
        #Далее нужно получить объект нашего экрана
        self.screen_rect = screen.get_rect()
        #Далее прописываем координаты нашей пушки и низ нашей пушки чтобы расположить на экране
        self.rect.centerx = self.screen_rect.centerx
        self.center = float(self.rect.centerx)
        self.rect.bottom = self.screen_rect.bottom
        self.mright = False
        self.mleft = False

    #Теперь напишем нашей пушке функцию, которая будет выводить её на экран, т.е. отрисовывать
    def output(self):
            #Рисование пушки (Метод Blit)
        self.screen.blit(self.image, self.rect) #1 действие для отрисовки пушки на экране


    def update_gun(self): #Функция для проверки позиции пушки
        #Обновление позиции пушки после нажатия вправо
        if self.mright and self.rect.right < self.screen_rect.right: #Если клавиша вправо нажата, то мы перемещаем пушку
            #Также вверху дописали чтобы пушка не уходила за пределы экрана при нажатии вправо
            self.center += 1.5
        if self.mleft and self.rect.left > 0:
            self.center -= 1.5

        self.rect.centerx = self.center

    def create_gun(self): #Создание пушки после смерти пушки (после обновления игры)
        self.center = self.screen_rect.centerx