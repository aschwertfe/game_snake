from random import randint

# rando = randint(min,max)

class Model():

    snake= None
    map = []
    food = None
    in_map=True
    self_kill=False

    def __init__(m,control):
        m.map=[[0]*20]*20
        m.snake=Snake(m)
        m.control=control
        # k Fütterungen der Schlange:
        for k in range(2):
            m.food = m.snake.parts[0]
            m.move_snake()
        #Erst hier wird das Essen random gesetzt:
        m.food= [randint(0, len(m.map)-1), randint(0, len(m.map[0])-1)]

    def move_snake(m):
        m.snake.move() #for checking if food is eaten
        return m.snake.parts,m.in_map,m.food,m.self_kill

    def set_food(m):
        #hier verbessern: Schlange kann viele Felder einnehmen, und dann wird food dahin gesetzt, wo es nicht soll
        m.food = [randint(0, len(m.map)-1), randint(0, len(m.map[0])-1)]

    def in_map(m,tuple):
        #schützt vor Überlauf in den minusbereich der Werte in den Listen.
        #schützt auch vor Fehlermeldung wenn Schlange außerhalb des Fensters und nicht gezeichnet werden kann
        if tuple[0] in range(0,len(m.map)) and tuple[1] in range(0,len(m.map[0])):
            return True
        else:
            return False

    def set_direction(m,new_direction):
        m.snake.set_direction(new_direction)


class Snake():

    direction=None #Uhrzeigersinn: 0 = oben, 1 = rechts, 2 = unten, 3 = links
    parts=None

    def __init__(snake, model):
        snake.m=model
        snake.direction = randint(0, 3)
        snake.parts = [[int(len(snake.m.map)/2), int(len(snake.m.map[0])/2)]] #[[randint(0, len(snake.m.map)), randint(0, len(snake.m.map[0]))]]
        snake.direction = randint(0, 3)

    def set_direction(snake, new_direction):
        if new_direction in [0,1,2,3]:
            snake.direction=new_direction

    def move(snake):

        #add last list element to snake (this is the new postion of head)
        if snake.direction%2 ==0:
            if snake.direction==0:
                snake.parts.append([snake.parts[-1][0]-1, snake.parts[-1][1]])
            elif snake.direction ==2:
                snake.parts.append([snake.parts[-1][0]+1, snake.parts[-1][1]])
        else:
            if snake.direction==1:
                snake.parts.append([snake.parts[-1][0], snake.parts[-1][1]+1])
            elif snake.direction ==3:
                snake.parts.append([snake.parts[-1][0], snake.parts[-1][1]-1])

        for tuple in snake.parts:
            if not snake.m.in_map(tuple):
                snake.m.in_map=False
        if snake.eats_itself():
            snake.m.self_kill=True

        # remove first list element from snake (only if not eaten)
        if snake.m.food in snake.parts:
                snake.eat()
        else:
            del snake.parts[0]

    def eat(snake):
        #Schwanz Feld ist bereits nicht gelöscht worden! Also ist die Schlange gewachsen
        snake.m.set_food()

    def eats_itself(snake):
        #check if there are some elements double in the snake!
        single_parts=set(map(tuple, snake.parts))
        if len(single_parts)==len(snake.parts):
            return False
        else:
            return True