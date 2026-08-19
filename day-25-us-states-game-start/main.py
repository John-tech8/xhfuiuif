import turtle
import pandas

screen=turtle.Screen()
screen.title("US States Game")
image="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data=pandas.read_csv("50_states.csv")
all_states=data.state.to_list()









ans_state=screen.textinput(title="Guess the state",prompt="what's another state name?")
print(ans_state)



if ans_state in all_states:
    t=turtle.Turtle()
    t.hideturtle()
    t.penup()
    t.goto



screen.exitonclick()