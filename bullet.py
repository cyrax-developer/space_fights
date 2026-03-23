import pygame



class Bullet(pygame.sprite.Sprite):
    def __init__(self, screen, gun): #Создаем пулю в том месте где находится пушка на экране
        super(Bullet, self).__init__()
        self.screen = screen
        self.rect = pygame.Rect(0, 0, 5, 12) #Здесь создаем пулю, задаем координаты где появляется пуля
        self.color = 34, 177, 76 #Цвет пули
        self.speed = 3 #Скорость изменение по оси Y, т.е скорость движения пули
        self.rect.centerx = gun.rect.centerx
        self.rect.top = gun.rect.top #Это чтобы пуля появлялась в верхней части нашей пушки, т.е. в верхней части нашего прямоугольника
        self.y = float(self.rect.y) #Чтобы пуля шла вверх по оси Y пока не дойдет до 0

    def update(self): #Чтобы пуля появилась на самом экране
        self.y -= self.speed #Координаты Y будет всегда уменьшаться на скорость которую задали
        self.rect.y = self.y

    #Теперь нужно отрисовать пулю на графическом экране
    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)