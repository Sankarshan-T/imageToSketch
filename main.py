import cv2
import customtkinter as ctk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SketchApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Pencil Sketch Generator")
        self.geometry("600x500")

        self.label = ctk.CTkLabel(self, text="Pencil Sketch Converter", font=("Inter", 24, "bold"))
        self.label.pack(pady=20)

        self.image_display = ctk.CTkLabel(self, text="No Image Selected", width=400, height=300, fg_color="#2b2b2b", corner_radius=10)
        self.image_display.pack(pady=10)

        self.upload_btn = ctk.CTkButton(self, text="Upload & Sketch", command=self.upload_image, font=("Inter", 14), height=40)
        self.upload_btn.pack(pady=20)

    def pencil_sketch(self, img_path):
        img = cv2.imread(img_path)
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        inverted = 255 - gray
        blurred = cv2.GaussianBlur(inverted, (31, 31), 0)
        
        sketch = cv2.divide(gray, 255 - blurred, scale=250.0)
        
        sketch = cv2.convertScaleAbs(sketch, alpha=0.9, beta=0)
        
        return sketch

    def upload_image(self):
        path = filedialog.askopenfilename()
        if not path:
            return

        sketch_img = self.pencil_sketch(path)
        
        color_coverted = cv2.cvtColor(sketch_img, cv2.COLOR_GRAY2RGB)
        pil_image = Image.fromarray(color_coverted)
        
        pil_image.thumbnail((400, 300))
        
        ctk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=pil_image.size)
        self.image_display.configure(image=ctk_image, text="")
        
        cv2.imwrite("my_masterpiece.png", sketch_img)

if __name__ == "__main__":
    app = SketchApp()
    app.mainloop()