import pygame, controls
from gun import Gun #Импортируем пушку
from pygame.sprite import Group #Импортируем класс Group чтобы помещать все пули при нажатии пользователя в контейнер
from stats import Stats
from scores import Scores


def run(): #Функция для Запуска и инициализация игры
    pygame.init() #Инициализация
    screen = pygame.display.set_mode((480, 670)) #screen это отображаемая область, в которой будут все графические элементы игры
    #set_mode((1200, 800)) - это графическое окно, и в кортеже пишем размеры окна
    pygame.display.set_caption("Космические битвы") #Заголовок (название) игры
    bg_color = (0, 0, 0) #Фоновый цвет нашего окна в формате RGB
    #Создаем объект пушки
    gun = Gun(screen) #2 действие для отрисовки пушки на экране
    bullets = Group() #Создали контейнер Bullets
    alines = Group()#Создаем контейнер с пришельцами на основе класса alien и передаем ему наш экран, затем должны отрисовать на экране внизу в While
    controls.create_army(screen, alines)
    stats = Stats()
    sc = Scores(screen, stats)

    while True: #Запускаем бесконечный цикл
        controls.events(screen, gun, bullets) #Обработка всех действий пользователя
        if stats.run_game:
            gun.update_gun()#Вызываем функцию, которая обновляет позицию пушки
            controls.update(bg_color, screen, stats, sc, gun, alines, bullets)
            controls.update_bullets(screen, stats, sc, alines, bullets)
            controls.update_alines(stats, screen, sc,  gun, alines, bullets)


run() #Запуск графического окна