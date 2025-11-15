import turtle 
import random
import math
import matplotlib.pyplot as plt
    

screen=turtle.Screen()                                        # Setting up the display window for Turtle                               
screen.setup(width=1.0, height=1.0)                           # Setting the size of the display window as full         
screen.bgcolor("lightblue")                                   # Setting the background color as light blue


rain_turtle_1=turtle.Turtle()                                 # Initializing the 11 turtles which are to be used to simulate the rain 
rain_turtle_2=turtle.Turtle()
rain_turtle_3=turtle.Turtle()
rain_turtle_4=turtle.Turtle()
rain_turtle_5=turtle.Turtle()
rain_turtle_6=turtle.Turtle()
rain_turtle_7=turtle.Turtle()
rain_turtle_8=turtle.Turtle()
rain_turtle_9=turtle.Turtle()
rain_turtle_10=turtle.Turtle()
rain_turtle_11=turtle.Turtle()


man = turtle.Turtle()                                         # Initializing a turtle to represent the man                              
man.shape("turtle")                                           # Changing the shape to a turtle
man.color("green")                                            # Changing the color of the man turtle to green
man.penup()
man.speed(10000)                                              # Increasing the speed of the turtle to reduce the time taken for positioning the turtles   


def position():                                               # Defining a function to Position each of the rain turtles at specified coordinates

    rain_turtle_1.setpos(-525,400)
    rain_turtle_2.setpos(-450,400)
    rain_turtle_3.setpos(-375,400)
    rain_turtle_4.setpos(-300,400)
    rain_turtle_5.setpos(-225,400)
    rain_turtle_6.setpos(-150,400)
    rain_turtle_7.setpos(-75,400)
    rain_turtle_8.setpos(0,400)
    rain_turtle_9.setpos(75,400)
    rain_turtle_10.setpos(150,400)
    rain_turtle_11.setpos(225,400)

def movement_of_rain_and_turtle():                             # Defining a function to move the man and simulate rain

    man.forward(100)                                           # Moving the man turtle by 100 units each time      

    for i in range(2):                                         # This 'for' loop is used to create 2 droplets of rain
        for i in range(1,12):                               
            eval(f"rain_turtle_{i}.forward(30)")               # For each of the 11 turtles, the statement written inside eval() will be executed. F-string is used to change the name of the turtle.

        for i in range(1,12):
            eval(f"rain_turtle_{i}.penup()")                   # For each of the 11 turtles, the statement written inside eval() will be executed. F-string is used to change the name of the turtle.

        for i in range(1,12):
            eval(f"rain_turtle_{i}.forward(30)")               # For each of the 11 turtles, the statement written inside eval() will be executed. F-string is used to change the name of the turtle.

        for i in range(1,12):
            eval(f"rain_turtle_{i}.pendown()")                 # For each of the 11 turtles, the statement written inside eval() will be executed. F-string is used to change the name of the turtle.


N=int(input("Enter the number of times you want to randomly generate the velocity of man"))                       # Taking input for the number of times to randomly generate the velocity of man
A=int(input("Enter the number of times you want to randomly generate the angle of rain with horizontal"))     # Taking input for the number of times to randomly generate the angle of rain with horizontal

Vel=[]

for T_vel in range(N):
     
     R_vel=[]
     Angle=[]
     m_vel=random.randrange(1,12)                               # Randomly generating the velocity of man in x direction
     print("The velocity of Turtle is",m_vel)
     Vel.append(["For Velocity",m_vel])                         # Appending the velocity of man in the Vel list
 
     for angle in range(A):

        for i in range(1,12):
            eval(f"rain_turtle_{i}.pencolor('blue')")
        for i in range(1,12):
            eval(f"rain_turtle_{i}.penup()")
        for i in range(1,12):
            eval(f"rain_turtle_{i}.speed(100)")

        position()                                                         # Positioning the rain turtles at their starting positions

        r_velx=random.randrange(4,10)                                      # Randomly generating the velocity of rain in x direction
        r_vely=random.randrange(4,10)                                      # Randomly generating the velocity of rain in y direction
        vel_rain=math.sqrt((r_velx**2)+(r_vely**2))                        # Calculating the net velocity of rain
        angle_rain=round(math.degrees(math.atan(r_vely/r_velx)),2)         # Calculating the angle rain makes with the horizontal

        Angle.append(angle_rain)

        rel_vel_in_x=r_velx-(m_vel)                                        # Calculating the relative velocity of rain w.r.t man in x direction

        if rel_vel_in_x!=0:                                                # If the relative velocity of rain w.r.t man is non-zero
            value=r_vely/rel_vel_in_x                         
            angle_deg=math.degrees(math.atan(value))                       # Calculating the relative angle of rain w.r.t man in degrees
        else:
            angle_deg=90                                                   # Taking the relative angle as 90 degrees if relative vel in x direction is zero 
            print("The velocity is undefined, angle is 90")
            R_vel.append(r_vely)
            continue
        rel_velocity=round(math.sqrt((rel_vel_in_x**2)+(r_vely**2)),2)     # Calculating the net relative velocity of rain w.r.t man

        R_vel.append(rel_velocity)

        plt.plot(Angle,R_vel,marker='X',markersize=15,fillstyle='left')    # Plotting the relative velocities and the angles on the graph

        for i in range(1,12):
            eval(f"rain_turtle_{i}.right({angle_rain})")      # Rotating the rain turtles towards the right by the angle calculated for rain
        
        for i in range(1,12):
            eval(f"rain_turtle_{i}.speed({vel_rain})")        # Setting the speed of the rain turtles as calculated
        
        x1_position =-350
        y1_position = 0
        man.speed(10000)  
        man.goto(x1_position, y1_position)                    # Positioning the man turtle on the starting point

        man.speed(m_vel)
        
        position()                                            # Positioning the rain turtles at their starting positions

        for i in range(1,12):
            eval(f"rain_turtle_{i}.pendown()")              

        for i in range(5):
            movement_of_rain_and_turtle()                     # Simulating the movement of man and rain 5 times

        for i in range(1,12):
            eval(f"rain_turtle_{i}.penup()")
        
        for i in range(1,12):
                eval(f"rain_turtle_{i}.clear()")              # Removing all the drawings made by all the rain turtles

        for i in range(1,12):
            eval(f"rain_turtle_{i}.left({angle_rain})")       # Adjusting the angle of rain turtles back to horizontal for the next set of angles
                
     print("The relative velocity",R_vel)
     print("The angles are",Angle)

plt.legend(Vel)                                               # Creating the legend for the graph
plt.xlabel("Angle(in degress)")                               # Defining the label for x-axis
plt.ylabel("Relative speed of Turtle w.r.t. Rain")            # Defining the label for y-axis
plt.title("Relative speed v/s Angle")                         # Defining the title of the plot
plt.show()                                                    # Displaying the plotted graph
