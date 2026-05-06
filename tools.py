import tkinter as tk
from PIL import Image, ImageTk 



def animate(path):
    
    # Tkinter setup
    root = tk.Tk()
    root.title("Knight's Tour Path")
    
    # Chessboard size and cell size
    chessboard_size = 640
    cell_size = chessboard_size // 8  # Each cell size
    
    # Create a canvas to draw the chessboard
    canvas = tk.Canvas(root, width=chessboard_size, height=chessboard_size)
    canvas.pack()
    
    # Load the knight image using Pillow
    knight_image = Image.open("D:\\USTHB\\M1\\S1\\RP\\knight-tour\\images\\knight.png")
    knight_image = knight_image.convert("RGBA")
    
    # Make white pixels transparent
    data = knight_image.getdata()
    new_data = [(255, 255, 255, 0) if item[:3] > (200, 200, 200) else item for item in data]
    knight_image.putdata(new_data)
    knight_image = knight_image.resize((cell_size, cell_size))
    knight_photo = ImageTk.PhotoImage(knight_image)
    
    # Draw the chessboard grid (8x8)
    for i in range(8):
        for j in range(8):
            color = '#EEEED2' if (i + j) % 2 == 0 else '#76A553'
            canvas.create_rectangle(i * cell_size, j * cell_size,
                                    (i + 1) * cell_size, (j + 1) * cell_size,
                                    fill=color, tags="square")
    
    # Create a knight image placeholder
    knight_item = canvas.create_image(cell_size / 2, cell_size / 2, image=knight_photo, tags="knight", anchor=tk.CENTER)
    
    def move_knight(x, y):
        # Update the knight's position
        canvas.coords("knight", x * cell_size + cell_size / 2, y * cell_size + cell_size / 2)
        # Update the square color
        update_square_color(x, y)
    
    def update_square_color(x, y):
        color = "#D6DB87" if (x + y) % 2 == 0 else "#9AAD4B"
        canvas.create_rectangle(
            x * cell_size, y * cell_size,
            (x + 1) * cell_size, (y + 1) * cell_size,
            fill=color, outline="", tags="square"
        )
        # Ensure the knight image stays on top
        canvas.tag_raise("knight")
    
    def animate_path(path, delay=500):
        def step_animation(step):
            if step < len(path):
                x, y = path[step]
                move_knight(x, y)
                canvas.create_text(x * cell_size + cell_size / 2, y * cell_size + cell_size / 2,
                                   text=str(step + 1), fill="#8C9C52", font=('Helvetica', 15, 'bold'))
                root.after(delay, step_animation, step + 1)
        step_animation(0)
    
    def start_animation():
        animate_path(path)
    
    start_button = tk.Button(root, text="Start", command=start_animation)
    start_button.pack()
    
    root.mainloop()