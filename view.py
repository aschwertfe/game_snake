import tkinter as tk

class Window(tk.Tk):

    fields=[]
    model=None

    def __init__(self, model, control):
        super().__init__()
        self.title("Snake")
        self.model=model
        self.control=control
        self.attributes('-topmost', True)  
        self.bind("<Key>", self.control.command_intake)
        # self.bind('<Up>', self.control.command_intake)
        # self.bind('<Down>', self.control.command_intake) 
        # self.bind('<Left>', self.control.command_intake)
        # self.bind('<Right>', self.control.command_intake)
        self.focus_force()

        #create all the colored labels = fields
        for row in range(len(model.map)):
            current_row=[]
            for col in range(len(model.map)):
                current_row.append(tk.Label(self,bg="light green",height=1,width=2))
                current_row[-1].grid(row=row,column=col)
            self.fields.append(current_row)

        #myButton.grid()


    def paint_snake(self,snake_position):
        for row in self.fields:
            for label in row:
                label.config(bg="light green")

        for tuple in snake_position:
            self.fields[tuple[0]][tuple[1]].config(bg="gray")

    def paint_food(self,position):
        self.fields[position[0]][position[1]].config(bg="red")

    def restart_button(self):
        self.top= tk.Toplevel()
        tk.Message(self.top, text='Game over - second try?').pack()
        self.top.button=tk.Button(self.top,text="Restart",command=self.control.restart).pack()
        #self.top.button.bind("<Key>",self.control.restart)
        # --> das wird über key im main Fenster geregelt

class field(tk.Label):

    def __init__(self):
        super().__init__()