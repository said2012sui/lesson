from tkinter import *
from random import randint 
from pygame import mixer

mixer.init()
звук_движения = mixer.Sound("burst.mp3")
звук_яблока = mixer.Sound("crystal.mp3")
звук_столкновения = mixer.Sound("strashnye-zvuki-dyavolskiy-smeh.mp3")

class ИграЗмейка:
    def __init__(self, холст, скорость):
        self.холст = холст
        self.скорость = скорость
        self.счет = 0
        self.змейка = [[10, 10]]
        self.яблоко = [randint(0, 59), randint(0, 59)]
        self.направление = (1, 0)
        self.холст.focus_set()
        self.холст.bind("<KeyPress>", self.сменить_направление)
        self.обновить_игру()

    def сменить_направление(self, событие):
        направления = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0)}
        if событие.keysym in направления:
            новое_направление = направления[событие.keysym]
            # Не позволяем разворачиваться в обратную сторону
            if (новое_направление[0] * -1, новое_направление[1] * -1) != self.направление:
                self.направление = новое_направление
                звук_движения.play()

    def переместить_змейку(self):
        новая_голова = [self.змейка[0][0] + self.направление[0],
                        self.змейка[0][1] + self.направление[1]]
        новая_голова = [новая_голова[0] % 60, новая_голова[1] % 60]

        if новая_голова in self.змейка:
            звук_столкновения.play()
            self.змейка = [[10, 10]]
            self.счет = 0
            return

        self.змейка.insert(0, новая_голова)

        if новая_голова == self.яблоко:
            self.яблоко = [randint(0, 59), randint(0, 59)]
            звук_яблока.play()
            self.счет += 1
        else:
            self.змейка.pop()

    def нарисовать_игру(self):
        self.холст.delete("all")  # Полностью очищаем холст

        # Отрисовка яблока (ярко-красный)
        яблоко_х, яблоко_у = self.яблоко
        self.холст.create_oval(яблоко_х * 10, яблоко_у * 10,
                               (яблоко_х + 1) * 10, (яблоко_у + 1) * 10,
                               fill="#44E405", outline="black")

        # Отрисовка змейки (голова — тёмно-зелёная, тело — салатовый)
        for i, (x, y) in enumerate(self.змейка):
            цвет = "#16023B" if i > 0 else "#145A32"
            self.холст.create_rectangle(x * 10, y * 10,
                                        (x + 1) * 10, (y + 1) * 10,
                                        fill=цвет, outline="#222")

        # Текущий счёт
        self.холст.create_text(50, 20, text=f"Счёт: {self.счет}", fill="white", font=("Arial", 20))

    def обновить_игру(self):
        self.переместить_змейку()
        self.нарисовать_игру()
        self.холст.after(self.скорость, self.обновить_игру)


def показать_меню():
    меню_рамка = Frame(окно, bg="#369633")
    меню_рамка.place(relx=0.5, rely=0.5, anchor=CENTER)

    def начать_игру(скорость):
        меню_рамка.destroy()
        холст.delete("all")  # Удаляем всё с холста
        игра = ИграЗмейка(холст, скорость)

    def выбрать_уровень():
        меню_рамка.destroy()
        уровень_рамка = Frame(окно, bg="#3700FF")
        уровень_рамка.place(relx=0.5, rely=0.5, anchor=CENTER)

        Label(уровень_рамка, text="jjjj", font=("Arial", 18), fg="white", bg="#222222").pack(pady=10)
        Button(уровень_рамка, text="чо там", font=("Arial", 14),
               command=lambda: [уровень_рамка.destroy(), начать_игру(200)]).pack(pady=5)
        Button(уровень_рамка, text="hard", font=("Arial", 14),
               command=lambda: [уровень_рамка.destroy(), начать_игру(100)]).pack(pady=5)
        Button(уровень_рамка, text="impossible", font=("Arial", 14),
               command=lambda: [уровень_рамка.destroy(), начать_игру(50)]).pack(pady=5)

    Button(меню_рамка, text="Играть", font=("Arial", 16), width=20,
           command=lambda: начать_игру(100)).pack(pady=10)
    Button(меню_рамка, text="Выбрать уровень", font=("Arial", 16), width=20,
           command=выбрать_уровень).pack(pady=10)
    Button(меню_рамка, text="Выход", font=("Arial", 16), width=20,
           command=окно.destroy).pack(pady=10)


# Запуск
окно = Tk()
окно.title("Змейка")
окно.configure(bg="black")
холст = Canvas(окно, width=600, height=600, bg="black", highlightthickness=0)
холст.pack()
показать_меню()
окно.mainloop()

