import turtle

# Set up the screen
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("gray")
screen.title("Rubik's Cube")

# Create a turtle object
t = turtle.Turtle()
t.speed(3)
t.pensize(2)

# Define colors for the cube faces
colors = {
    "white": "white",
    "yellow": "yellow",
    "blue": "blue",
    "green": "green",
    "red": "red",
    "orange": "orange"
}

# --- Functions to draw cube parts ---

def draw_square(size, color):
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    t.end_fill()

def draw_face(x, y, size, face_colors):
    t.penup()
    t.goto(x, y)
    t.pendown()
    
    for row in range(3):
        for col in range(3):
            # Move to the correct position for the square
            t.penup()
            t.goto(x + col * size, y - row * size)
            t.pendown()
            
            # Get the color for the square
            color_index = row * 3 + col
            color_name = face_colors[color_index]
            draw_square(size, colors[color_name])

# --- Draw the front face (White) ---
front_face_colors = ["red", "white", "blue", "yellow", "green", "red", "orange", "blue", "white"]
draw_face(-150, 150, 50, front_face_colors)

# --- Draw the top face (Green) ---
t.penup()
t.goto(-150, 150)
t.pendown()
t.setheading(60) # Angle for the top face
t.forward(150)
t.left(120)
t.forward(150)
t.left(60)
t.forward(150)

# --- Draw the right face (Red) ---
t.penup()
t.goto(0, 150)
t.pendown()
t.setheading(300) # Angle for the right face
t.forward(150)
t.left(60)
t.forward(150)
t.left(120)