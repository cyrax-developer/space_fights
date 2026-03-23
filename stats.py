class Stats():
    #Отслеживание статистики игры

    def __init__(self): #Инициализирует статистику
        self.reset_stats()
        self.run_game = True
        with open("high_score.txt", "r") as f: #r в кавычках это режим чтения
            self.high_score = int(f.readline()) #Создали новый атрибут чтобы сохранял рекорд всегда и не сбрасывался при каждой новой игре

    def reset_stats(self): #Статистика изменяющаяся во время игры
        self.guns_left = 3 #Указываем количество жизней пушки
        self.score = 0 #Текущий счет