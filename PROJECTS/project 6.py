"""THIS IS MY FIFTH PYTHON PROJECT"""
#NAME: slide show  
from itertools import cycle
from PIL import image, imageTk
import time
import tkinter as tk

root = tk.Tk()
root.title("Image slideshow viewer")

image_paths =[
    r"c:\Users\admin\OneDrive\Pictures\mahesh.jpeg"
    r"c:\Users\admin\OneDrive\Pictures\bhaiya .jpg"
    r"c:\Users\admin\OneDrive\Pictures\bhaya.jpg"
]

image_size = (1080,1080)
images = [images.Open(path).resize(image_size) for path in image_paths]
photo_images = [image.PhotoImage(images) for image in images]

label = tk.Label(root)
label.pack()

def update_image():
    for photo_image in photo_images:
        label.config(image = photo_image)
        label.update()
        time.sleep(3)
slideshow = cycle(photo_images)

def start_slideshow():
    for _ in range(len(image_paths)):
        update_image()

play_button = tk.Button(root,text = "play slideshow",command=start_slideshow)  
play_button.pack()

root.mainloop()