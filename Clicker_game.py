import tkinter as tk

main_window = tk.Tk()
main_window.geometry('600x600')
main_window.title('Clicker')

class Data:
    boost_click = 1
    points = 0
    can_buy = True
    level = 1
    level_up_point = 10000
    hard_mode = False

def change():
    text_points.config(text=f"Boost clicks - {Data.boost_click} \n"
                            f"Your points - {Data.points}")
    if Data.level < 3:
        text_level_up.config(text=f"Level: {Data.level}        Level up - {Data.level_up_point} points")
    else:
        text_level_up.config(text=f"Level: {Data.level}")

def clicked():
    Data.points += Data.boost_click
    if Data.hard_mode:
        if Data.points > 200:
            Data.points -= 1
            if Data.points > 500:
                Data.points -= 10
                if Data.points > 1000:
                    Data.points -= 100
                    if Data.points > 10000:
                        Data.points -= 5000
    change()

def but_level():
    if Data.level == 1:
        if Data.points > (Data.level_up_point - 1):
            Data.points -= Data.level_up_point
            Data.level += 1
            Data.level_up_point = 100000
    elif Data.level == 2:
        if Data.points > (Data.level_up_point - 1):
            Data.points -= Data.level_up_point
            Data.level += 1
    change()

def module_buy(first_level, second_level, third_level, button):
    if Data.level == 1:
        if Data.can_buy:
            if Data.points > first_level or Data.points == first_level:
                Data.points -= first_level
                Data.boost_click += first_level / 10
                button.config(text=f"Buy +{first_level / 10} click")
                change()
            else:
                button.config(text="bro, you need more points")
        else:
            Data.boost_click += first_level / 10
            button.config(text=f"Buy +{first_level / 10} click")
            change()
    elif Data.level == 2:
        if Data.can_buy:
            if Data.points > second_level or Data.points == second_level:
                Data.points -= second_level
                Data.boost_click += second_level / 10
                button.config(text=f"Buy + {second_level / 10} clicks")
                change()
            else:
                button.config(text="bro, you need more points")
        else:
            Data.boost_click += second_level / 10
            button.config(text=f"Buy +{second_level / 10} clicks")
            change()
    elif Data.level == 3:
        if Data.can_buy:
            if Data.points > third_level or Data.points == third_level:
                Data.points -= third_level
                Data.boost_click += third_level / 10
                button.config(text=f"Buy +{third_level / 10} clicks")
                change()
            else:
                button.config(text="bro, you need more points")
        else:
            Data.boost_click += third_level / 10
            button.config(text=f"Buy +{third_level / 10} clicks")
            change()

def buy():

    module_buy(10, 500, 1000, button_buy1)

def buy2():
    module_buy(100, 5000, 10000, button_buy2)

def code():
    if text_code.get(1.0, tk.END).strip() == "cheat_code.1234":
        Data.points += 1234
        change()
    elif text_code.get(1.0, tk.END).strip() == "cheat_code.i_want_more_points":
        Data.points += 999999
        change()
    elif text_code.get(1.0, tk.END).strip() == "command.reset":
        Data.points = 0
        Data.boost_click = 0
        change()
    elif text_code.get(1.0, tk.END).strip() == "cheat_code.cheat":
        Data.boost_click += 999999999999
        change()
    elif text_code.get(1.0, tk.END).strip() == "command.lol":
        text_ok.config(text="LOL", font="Arial")
        text_buy1.config(text="LOL", font="Arial")
        text_buy2.config(text="LOL", font="Arial")
        button_buy1.config(text="LOL", font="Arial")
        button_buy2.config(text="LOL", font="Arial")
        button_click.config(text="LOL", font="Arial")
    elif text_code.get(1.0, tk.END).strip() == "command.can_buy=False":
        Data.can_buy = False
    elif text_code.get(1.0, tk.END).strip() == "command.can_buy=True":
        Data.can_buy = True
    elif text_code.get(1.0, tk.END).strip() == "cheat_code.cheat_2":
        Data.boost_click += 999999999999999999999999999999999999999999 ^ 100
        Data.points += 999999999999999999999999999999999999999999 ^ 100
        change()
    elif text_code.get(1.0, tk.END).strip() == "command.level=4":
        Data.level = 4
    elif text_code.get(1.0, tk.END).strip() == "command.level=5":
        Data.level = 5
    elif text_code.get(1.0, tk.END).strip() == "command.level=6":
        Data.level = 6
    elif text_code.get(1.0, tk.END).strip() == "command.level=7":
        Data.level = 7
    elif text_code.get(1.0, tk.END).strip() == "command.level=8":
        Data.level = 8
    elif text_code.get(1.0, tk.END).strip() == "command.hard_mode=True":
        Data.hard_mode = True
    elif text_code.get(1.0, tk.END).strip() == "command.hard_mode=False":
        Data.hard_mode = False
    elif text_code.get(1.0, tk.END).strip() == "command.main_window:Destroy":
        main_window.destroy()

button_click = tk.Button(main_window,
                         text="Click",
                         font=("Times", 10, "bold"),
                         command=lambda: clicked(),
                         width=30,
                         height=2)

text_points = tk.Label(main_window,
                       text=f"Boost clicks - {Data.boost_click} \n"
                       f"Your points - {Data.points}",
                       font=("Times", 10, "bold"),
                       width=30,
                       height=2)

text_info = tk.Label(main_window,
                     text=f"1 click - +1 point :)",
                     width=15,
                     height=2)

text_ok = tk.Label(main_window,
                   text="Shop:",
                   font=("Times", 10, "bold"),
                   width=20,
                   height=2)

level_up = tk.Button(main_window,
                     text="Level up",
                     command=lambda: but_level(),
                     width=20,
                     height=1)

text_level_up = tk.Label(main_window,
                         text=f"Level: {Data.level}        Level up - {Data.level_up_point} points",
                         font=("Times", 10, "bold"),
                         width=30,
                         height=2)

button_buy1 = tk.Button(main_window,
                        text="Buy +1 click",
                        font=("Times", 10, "bold"),
                        command=lambda: buy(),
                        width=30,
                        height=2)

text_buy1 = tk.Label(main_window,
                     text="+1 click - 50 points",
                     font=("Times", 10, "bold"),
                     width=20,
                     height=1)

button_buy2 = tk.Button(main_window,
                        text="Buy +10 click",
                        font=("Times", 10, "bold"),
                        command=lambda: buy2(),
                        width=30,
                        height=2)

text_buy2 = tk.Label(main_window,
                     text="+10 click - 250 points",
                     font=("Times", 10, "bold"),
                     width=20,
                     height=1)

text_code = tk.Text(main_window,
                    background="light gray",
                    font=("Arial", 10),
                    width=30,
                    height=1)

button_enter_code = tk.Button(main_window,
                              text="Enter",
                              command=lambda: code(),
                              font=("Times", 10, "bold"),
                              width=15,
                              height=1)

text_author = tk.Label(main_window,
                       text="by Aleksandrov Lev",
                       width=15,
                       height=1
                       )

button_click.grid(column=1, row=1)
text_points.grid(column=2, row=1)
text_info.grid(column=3, row=1)

text_ok.grid(column=1, row=2)

button_buy1.grid(column=1, row=3)
text_buy1.grid(column=2, row=3)

button_buy2.grid(column=1, row=4)
text_buy2.grid(column=2, row=4)

level_up.grid(column=1, row=5)
text_level_up.grid(column=2, row=5)

text_code.grid(column=1, row=6)
button_enter_code.grid(column=2, row=6)

text_author.grid(column=1, row=7)

main_window.mainloop()