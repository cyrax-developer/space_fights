import pygame, sys #Модуль sys, для того чтобы обрабатывать события и закрывать окно программы
from bullet import Bullet
from aline import Aline
import time

#Пишем функцию, которая будет обрабатывать события (все действия пользователя)
def events(screen, gun, bullets):
    for event in pygame.event.get():  # тут получаем все действия пользователя
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN: #Если клавиша нажата то:
            #Вправо
            if event.key == pygame.K_RIGHT: #Это стрелка вправо на клаве
                gun.mright = True #после нажатия клавиши нам нужно передвинуть пушку вправо
            #Влево
            elif event.key == pygame.K_LEFT: #Это стрелка влево на клаве
                    gun.mleft = True
            #Пробел, чтобы стрелять пулями
            elif event.key == pygame.K_SPACE:
                new_bullet = Bullet(screen, gun)
                bullets.add(new_bullet)
        elif event.type == pygame.KEYUP:
            # Вправо
            if event.key == pygame.K_RIGHT: #Если клавиша отжата то:
                gun.mright = False
            # Влево
            elif event.key == pygame.K_LEFT:
                gun.mleft = False


def update(bg_color, screen, stats, sc, gun, alines, bullets): #Функция ответственная за обновление экрана
    screen.fill(bg_color)  # Заливка нашего экрана
    sc.show_score()
    for bullet in bullets.sprites(): #Пишем цикл, чтобы пули создавались до того, пока не отрисовалась сама пушка,
        # так как если бы цвет был различный, то как будто пуля выходила бы не из пушки
        bullet.draw_bullet()
    gun.output()  # 3 действие для отрисовки пушки на экране
    alines.draw(screen)#Добавляем наш объект пришельца
    pygame.display.flip()  # Прорисовали последний экран, чтобы после завершения игры не было пустого экрана

def update_bullets(screen, stats, sc, alines, bullets): #Эта функция будет обновлять позиции пуль (удалять пули после выхода из экрана)
    bullets.update() # Чтобы отрисовать и поместить на экран наши пули
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
    collisions = pygame.sprite.groupcollide(bullets, alines, True, True) #Это метод для обновления позиции пуль. Метод groupcollide сравнивает два прямоугольника (пули и пришельца) и если один попадает на другой образуется словарь в котором ключ это пуля, а значение это пришелец
#True и True это означает что при соприкосновении двух прямоугольников будет удаляться и пуля и пришелец
    if collisions:
        for alines in collisions.values():
            stats.score += 10 * len(alines)
        sc.image_score()
        check_high_score(stats, sc)
        sc.image_guns()

    if len(alines) == 0:
        bullets.empty()
        create_army(screen, alines)



    #Чтобы проверить действительно ли удаляются пули,
    # функция update_bullets будет выводить в консоле длину контейнера с пульками
    # print(len(bullets))
def gun_kill(stats, screen, sc, gun, alines, bullets): #Столкновение пушки и армии
    if stats.guns_left > 0:
        stats.guns_left -= 1 #Если пришельцы столкнулись с пушкой то минус 1 жизнь
        sc.image_guns()
        alines.empty() #Очищаем всех пришельцев после смерти пушки
        bullets.empty()
        create_army(screen, alines) #создаем заново армию пришельцев
        gun.create_gun()
        time.sleep(1) #Задаем таймер в 2 секунды для перезагрузки
    else:
        stats.run_game = False
        sys.exit()


def update_alines(stats, screen, sc, gun, alines, bullets): #Обновляет позицию пришельцев
    alines.update()
    if pygame.sprite.spritecollideany(gun, alines):
        gun_kill(stats, screen, sc, gun, alines, bullets)
    alines_check(stats, screen, sc, gun, alines, bullets)

def alines_check(stats, screen, sc, gun, alines, bullets): #Проверка дошли ли пришельцы до края (до пушки)
    screen_rect = screen.get_rect()
    for aline in alines.sprites():
        if aline.rect.bottom >= screen_rect.bottom:
            gun_kill(stats, screen, sc, gun, alines, bullets)
            break

#Создаем армию пришельцев
def create_army(screen, alines):
    aline = Aline(screen)
    aline_width = aline.rect.width
    number_aline_x = int((480 - 2 * aline_width) / aline_width)
    aline_height = aline.rect.height #Подтягиваем высоту пришельца чтобы рассчитать сколько может быть рядов
    number_aline_y = int((650 - 100 - 2 * aline_height) / aline_height)

    for row_number in range(number_aline_y):
        for aline_number in range(number_aline_x):
            aline = Aline(screen)
            aline.x = aline_width + (aline_width * aline_number)
            aline.y = aline_height + (aline_height * row_number)
            aline.rect.x = aline.x
            aline.rect.y = aline.rect.height + (aline.rect.height * row_number)
            alines.add(aline)

def check_high_score(stats, sc): #Проверка новых рекордов (эта функция будет вызываться каждый раз когда пуля будет попадать в пришельца, чтобы постоянно шла проверка)
    if stats.score > stats.high_score:
        stats.high_score = stats.score
        sc.image_high_score()
        with open("high_score.txt", "w") as f: # w это режим записи
            f.write(str(stats.high_score))
