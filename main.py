import cv2
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SketchApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Pencil Sketch Studio")
        self.geometry("700x650")
        
        self.processed_sketch = None 

        self.label = ctk.CTkLabel(self, text="Pencil Sketch Studio", font=("Inter", 28, "bold"))
        self.label.pack(pady=20)

        self.image_display = ctk.CTkLabel(self, text="Upload a photo", width=500, height=350, fg_color="#1a1a1a", corner_radius=15)
        self.image_display.pack(pady=10)

        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(pady=20)

        self.upload_btn = ctk.CTkButton(self.btn_frame, text="Upload & Process", command=self.upload_image, font=("Inter", 14, "bold"), height=45, corner_radius=10)
        self.upload_btn.grid(row=0, column=0, padx=10)
        
        self.save_btn = ctk.CTkButton(self.btn_frame, text="Save Sketch", command=self.save_image, fg_color="#2ecc71", hover_color="#27ae60", width=160, height=45, corner_radius=8)
    
    def pencil_sketch_logic(self, img_path):
        img = cv2.imread(img_path)
        if img is None: return None
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        inverted = 255 - gray
        blurred = cv2.GaussianBlur(inverted, (31, 31), 0)
        sketch = cv2.divide(gray, 255 - blurred, scale=256.0)
        
        sketch = cv2.multiply(sketch, sketch, scale=1/255.0)
        
        kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
        sketch = cv2.filter2D(sketch, -1, kernel)
        
        final_sketch = cv2.convertScaleAbs(sketch, alpha=1.2, beta=-30)
        
        return final_sketch
    
    def upload_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png")])
        if not path: return

        self.processed_sketch = self.pencil_sketch_logic(path)
        
        if self.processed_sketch is not None:
            sketch_rgb = cv2.cvtColor(self.processed_sketch, cv2.COLOR_GRAY2RGB)
            pil_img = Image.fromarray(sketch_rgb)
            
            display_size = (500, 350)
            ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=display_size)
            
            self.image_display.configure(image=ctk_img, text="")
            self.save_btn.grid(row=0, column=1, padx=10)
            
    def save_image(self):
        if self.processed_sketch is None:
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG file", "*.png"), ("JPEG file", "*.jpg")],
            title="Save your sketch"
        )
        
        if file_path:
            cv2.imwrite(file_path, self.processed_sketch)
            messagebox.showinfo("Saved", "Your sketch has been saved successfully!")
            
if __name__ == "__main__":
    app = SketchApp()
    app.mainloop()