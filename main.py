import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import os

class ImageToPDFConverter:
    def __init__(self, master):
        self.master = master
        master.title("🖼️ Image to PDF Converter")
        master.geometry("500x400")
        master.resizable(False, False)
        master.configure(bg="#1e1e2f")  # Dark background

        self.image_paths = []

        # ---- Title ----
        self.title_label = tk.Label(master, text="Select Images to Convert to PDF", 
                                    font=("Helvetica", 16, "bold"), fg="white", bg="#1e1e2f")
        self.title_label.pack(pady=15)

        # ---- Buttons Frame ----
        self.button_frame = tk.Frame(master, bg="#1e1e2f")
        self.button_frame.pack(pady=10)

        self.select_button = tk.Button(self.button_frame, text="➕ Select Images", command=self.select_images,
                                       font=("Helvetica", 12), bg="#00bfff", fg="white", activebackground="#009acd")
        self.select_button.grid(row=0, column=0, padx=10, pady=5)

        self.convert_button = tk.Button(self.button_frame, text="📄 Convert to PDF", command=self.convert_to_pdf,
                                        font=("Helvetica", 12), bg="#32cd32", fg="white", activebackground="#228b22")
        self.convert_button.grid(row=0, column=1, padx=10, pady=5)

        # ---- Selected images list ----
        self.list_label = tk.Label(master, text="Selected Images:", font=("Helvetica", 12, "bold"),
                                   fg="white", bg="#1e1e2f")
        self.list_label.pack(pady=(20,5))

        self.listbox_frame = tk.Frame(master)
        self.listbox_frame.pack(padx=20, fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(self.listbox_frame)
        self.scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(self.listbox_frame, selectmode="extended", yscrollcommand=self.scrollbar.set,
                                  font=("Helvetica", 10), bg="#2e2e3f", fg="white", selectbackground="#00bfff")
        self.listbox.pack(fill="both", expand=True)
        self.scrollbar.config(command=self.listbox.yview)

    def select_images(self):
        file_paths = filedialog.askopenfilenames(title="Select Images",
                                                 filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp")])
        if file_paths:
            for path in file_paths:
                if path not in self.image_paths:
                    self.image_paths.append(path)
                    self.listbox.insert(tk.END, os.path.basename(path))

    def convert_to_pdf(self):
        if not self.image_paths:
            messagebox.showwarning("No Images", "Please select images first!")
            return

        pdf_path = filedialog.asksaveasfilename(title="Save PDF As",
                                                defaultextension=".pdf",
                                                filetypes=[("PDF files", "*.pdf")])
        if not pdf_path:
            return

        image_list = []
        try:
            for img_path in self.image_paths:
                img = Image.open(img_path)
                if img.mode == "RGBA":
                    img = img.convert("RGB")
                image_list.append(img)

            if image_list:
                image_list[0].save(pdf_path, save_all=True, append_images=image_list[1:])
                messagebox.showinfo("Success ✅", f"PDF saved at:\n{pdf_path}")
                # Clear selection
                self.listbox.delete(0, tk.END)
                self.image_paths.clear()
            else:
                messagebox.showerror("Error ❌", "No valid images to convert.")
        except Exception as e:
            messagebox.showerror("Error ❌", f"Failed to create PDF:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageToPDFConverter(root)
    root.mainloop()