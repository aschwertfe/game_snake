import view as v
import model
import time
import threading

#unbedingt noch die inputs hier implementieren!

class Controller():

    f=None

    def __init__(self):

        self.time_round = 300
        self.m = model.Model(self)
        self.f = v.Window(self.m, self)
        self.after_id = self.f.after(1000, self.snake_live)
        self.f.mainloop()

    def game_over(self):
        print("Game over")
        self.f.after_cancel(self.after_id)
        self.f.restart_button()

    def snake_live(self):
        #print(self.m.snake.parts)
        snake_position,in_map,food_position,self_kill=self.m.move_snake()
        if in_map and not self_kill:
            self.f.paint_snake(snake_position)
            self.f.paint_food(food_position)
            self.f.after(self.time_round, self.snake_live)
        else:
            self.game_over()

    def restart(self):
        print('restart')
        if hasattr(self.f,'top'):
            self.f.top.destroy()
        self.m= model.Model(self)
        self.f.model=self.m
        self.snake_live()

    def command_intake(self, event):
        if event.keysym == "Return":
            self.restart()
        else:
            switcher = {
                38: 0, #oben, Windows: 38 
                39: 1, #rechts, Windows: 38
                40: 2,  #unten, Windows: 38
                37: 3,  #links, Windows: 38
                126: 0, # Up (macOS)
                124: 1, # Right (macOS)
                125: 2, # Down (macOS)
                123: 3  # Left (macOS)
            }
            switcher = {
                'Up' : 0,
                'Right': 1,
                'Down': 2,
                'Left': 3
            }
            new_direction = switcher.get(event.keysym)
            
            print(new_direction)
            self.m.set_direction(new_direction)

runner= Controller()



