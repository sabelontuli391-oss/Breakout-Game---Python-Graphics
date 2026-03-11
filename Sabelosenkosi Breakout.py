# -*- coding: utf-8 -*-
"""
Created on Fri Jun 13 16:35:43 2025

@author: sabelo
"""



#Decleration
from graphics import *
import time

#Circle class
class Vcircle(Circle): #Creates a new class called Vcircle that inherates from the cirle class in graphics
    def __init__(self, center, radius, velocity=[0, 0]): #this is the contrustor that runs when you create a Vcircle. it follows the shown parameters
        super().__init__(center, radius) # Creates the actual circle with the given Center and radius
        self.velocity = velocity # Stores how fast and in which direction the object twill move
        
#block class for easier management     
class Block(Rectangle): #Defines the class block which inherates from Rectangle in graphics.py
    def __init__(self, p1, p2, color="blue"): #constructs the block with the following parameters
        Rectangle.__init__(self, p1, p2) #calls the perant class to create the rectangle
        self.setFill(color) #Sets the colour of the block to the value of the color earlier stated "blue"
        self.setOutline("white") # Sets the outline of the rectangle to white
        
# block spawning function
def spawn(w, rows=3, block_width=50, block_height=20, gap=5, start_y=30): # Defines a function called spawn with the following attributes
    blocks = [] # creates an empty list that will store each block created sp you can keep track on all the blocks
    num_blocks = (w.getWidth() - gap) // (block_width + gap) # Calculates how many blocks will fit horizontally across a window
    for row in range(rows): #starts a loop that runs once for each row of blocks
        y1 = start_y + row * (block_height + gap) #Inducates the Y1 co-ordinate
        y2 = y1 + block_height #Indicates the Y2 co-ordinate
        for i in range(num_blocks): #Loops thorugh the number of blocks that fit in one row
            x1 = gap + i * (block_width + gap) #Calculates the X-position of the block's Left edge
            x2 = x1 + block_width #Right edge of the block
            block = Block(Point(x1, y1), Point(x2, y2), color="blue") #creates the blocks from the top left ot the bottom right 
            block.draw(w) # Draws the blocks on the window
            blocks.append(block) # adds the blocks to your list so you can later check for collisions, ect.
    return blocks #Returns the list of blocks created so you can modify them in game


#Game logic 
def play_game(w): #defines a function called play game with the" W" parameter where the game will be played
    ww =w.getWidth() #gets and stores the width of the window in ww
    hw = w.getHeight() #Gets and stores the height of the window in "hw"
    
    vx = 150 #defines the velocity of the ball in the x direction
    vy = -180 #defiens te velocity of the ball in the Y direction
    dt = 0.01 # Time step in seconds for movement updates
    
    
    
    #Ball
    ball = Vcircle(Point(ww / 2, hw / 2), 10, [vx, vy]) #Creates Vcircle with eht following parameters
    ball.setFill("white") #Sets the ball color to white
    ball.draw(w) #draws the ball in the window  
    
    
    # Paddle
    paddle_width = 70 #defines the width of the paddle
    paddle_height = 10 #Defines the height of the paddle
    paddle_y = hw - 20 #defines the paddle position from the bottom of the screen
    paddle = Rectangle(Point(ww / 2 - paddle_width / 2, paddle_y),
                       Point(ww / 2 + paddle_width / 2, paddle_y + paddle_height)) #Draws the paddle as a rectangle centered horizontally in the window
    paddle.setFill("purple") # Colour of the paddle
    paddle.setOutline("white") # outline colour of the paddle
    paddle.draw(w) #Draws the paddle in the window
    
    
    #Score
    score = 0 #defult value of the score
    score_text = Text(Point(ww - 40, 20), f"Score: {score}") #score table position
    score_text.setTextColor("white") #Text colour
    score_text.setSize(12) #size of the text
    score_text.draw(w) #draws the score pannel on the window
    
    
    # Blocks
    blocks = spawn(w, rows=3) # draws the rows of blocks for the initial set of blocks
    
    #Menu
    start_message = Text(Point(ww / 2, hw / 2), "Press 'L' to Start") #position of the message
    start_message.setSize(16) # size of the message
    start_message.setTextColor("green") # Sets the colour of the message
    start_message.draw(w) #adds the image to the window

    while True:
        key = w.checkKey().lower()  #checks if the key L has been pressed
        if key == 'l': # If the Value "l" has been pressed
            start_message.undraw() #undraws the start message
            break #ends the loop
        elif key == 'q': #if Q is pressed
            w.close() #close the window
            return  #quit the game
            
    while True:
    # Game loop
   #while True: # Starts an infinite loop
        time.sleep(dt) # controls the frames of the game
        key = w.checkKey() #checks if the player has pressed a key and then returns it to the game as a string
        
        
        # Move paddle
        if key == "Left" and paddle.getP1().x > 0: # if the left arrow was pressed and the left side of the paddle isn't off the screen
            paddle.move(-12, 0) # Move the paddle left by -10
        elif key == "Right" and paddle.getP2().x < ww: 
            paddle.move(12, 0) # if the right key is pressed and the right side of the paddle is in the screen move right.
        elif key == "q":
            w.close()
            return  # If Q is pressed then quit the game
        
        # Move ball
        ball.move(ball.velocity[0] * dt, ball.velocity[1] * dt) # moves the ball besed on it's veloocity and time step
        
        # Ball position
        radius = ball.getRadius() #Stores the radius of the ball
        cx, cy = ball.getCenter().getX(), ball.getCenter().getY() # Gets the co-ordinates of the ball for collision checks
        
        
        # Bounce off walls
        if cx - radius <= 0 or cx + radius >= ww: #if the balln hits the corners
            ball.velocity[0] *= -1 # negate the value of velocity
        if cy - radius <= 0: # If the ball hits the roof the window
            ball.velocity[1] *= -1 # Negate the value of the ball
            
            
        # Padlle collision
        if paddle.getP1().x < cx < paddle.getP2().x and paddle.getP1().y < cy + radius < paddle.getP2().y: # if the ball is within the paddles width bounce the ball upwards
            ball.velocity[1] *= -1.001 # negate the Y velocity of the ball and increase the speed by a factor of 0.001
            
        # Block collisions
        hit_blocks = [] #Stores the amount of collided balls 
        for block in blocks: # loops through all blocks on the screen
            if block.getP1().x <= cx <= block.getP2().x and block.getP1().y <= cy <= block.getP2().y: #if the balls center is inside the blocks rectangle
                hit_blocks.append(block) # add the blocks to the hit blocks list
                ball.velocity[1] *= -1 # reverse the directon of the block
                score += 1 #increase score by one
                score_text.setText(f"Score: {score}") #update the score text on the screen
                
        for block in hit_blocks:
            block.undraw() # Removes the block from the screen
            blocks.remove(block) # Removes the block from the list so it's no longer checked for collisions
            
        if not blocks: #checks if all blocks are empty
            blocks = spawn(w, rows=3) #if so, spawn new row of blocks
            
        # Game over
        if cy + radius >= hw: # if ball hits the floor, end the game
            return "restart"
        
            
# Main program loop
def main():
    w = GraphWin("Breakout Game", 700, 500) # Creates window titled breakout Game  with said width and height
    w.setBackground("black") #Sets background to black
    
    while True:
        result = play_game(w) # Starts an infinitte loop where the game can be played repeatedly
        
        if result == "quit":
            break # Stops the game if the input of "quit" was pressed
        
        
        # Show reset prompt
        message = Text(Point(350, 250), "Game Over!\nPress R to Restart or Q to Quit") #sets the "Game over" text
        message.setSize(14) #size of the text
        message.setTextColor("red") #sets teh coloir of the text
        message.draw(w) #draws the text
        
        while True: #starts another loop that waits for the player to press R or Q
            key = w.checkKey().lower() #catches lower case letters aswell
            if key == "r": # if R is pressed
                for item in w.items[:]:
                    item.undraw() #removes all items from the game
                    
                message.undraw() #undraws the "Game Over" message from the window
                break #ends the loop
            elif key == "q": #or if Q is pressed
                w.close() # Close the window of the game
                return #ends the program entirely
            
main() # This calls the main function and starts the whole game
