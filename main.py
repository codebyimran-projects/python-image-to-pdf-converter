import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os


class ImageToPDFConverter:
    def __init__(self, master):
        self.master = master
        self.image_paths = []

        master.title("Image to PDF Converter")
        master.geometry("580x560")
        master.resizable(False, False)
        master.configure(bg="#0f0f13")

        self._build_ui()

    # ------------------------------------------------------------------ #
    #  UI CONSTRUCTION                                                     #
    # ------------------------------------------------------------------ #

    def _build_ui(self):
        # ── Top accent bar ────────────────────────────────────────────── #
        accent_bar = tk.Frame(self.master, bg="#4f8ef7", height=3)
        accent_bar.pack(fill="x", side="top")

        # ── Header ───────────────────────────────────────────────────── #
        header = tk.Frame(self.master, bg="#0f0f13", pady=22)
        header.pack(fill="x", padx=30)

        tk.Label(
            header,
            text="IMAGE  TO  PDF",
            font=("Courier", 18, "bold"),
            fg="#ffffff",
            bg="#0f0f13",
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Select, arrange, and convert images into a single PDF document.",
            font=("Courier", 9),
            fg="#5a5a72",
            bg="#0f0f13",
        ).pack(anchor="w", pady=(3, 0))

        # ── Divider ───────────────────────────────────────────────────── #
        tk.Frame(self.master, bg="#1e1e2a", height=1).pack(fill="x", padx=30)

        # ── Action Buttons ────────────────────────────────────────────── #
        btn_frame = tk.Frame(self.master, bg="#0f0f13", pady=18)
        btn_frame.pack(fill="x", padx=30)

        self.select_btn = self._make_button(
            btn_frame,
            text="SELECT IMAGES",
            bg="#1a1a26",
            fg="#4f8ef7",
            hover_bg="#22223a",
            command=self.select_images,
        )
        self.select_btn.pack(side="left", padx=(0, 10))

        self.clear_btn = self._make_button(
            btn_frame,
            text="CLEAR LIST",
            bg="#1a1a26",
            fg="#888898",
            hover_bg="#22223a",
            command=self.clear_list,
        )
        self.clear_btn.pack(side="left")

        self.convert_btn = self._make_button(
            btn_frame,
            text="CONVERT TO PDF",
            bg="#4f8ef7",
            fg="#ffffff",
            hover_bg="#6aa0ff",
            command=self.convert_to_pdf,
        )
        self.convert_btn.pack(side="right")

        # ── List section ──────────────────────────────────────────────── #
        list_header = tk.Frame(self.master, bg="#0f0f13")
        list_header.pack(fill="x", padx=30)

        tk.Label(
            list_header,
            text="SELECTED FILES",
            font=("Courier", 8, "bold"),
            fg="#5a5a72",
            bg="#0f0f13",
        ).pack(side="left")

        self.count_label = tk.Label(
            list_header,
            text="0 files",
            font=("Courier", 8),
            fg="#4f8ef7",
            bg="#0f0f13",
        )
        self.count_label.pack(side="right")

        # ── Listbox container ─────────────────────────────────────────── #
        list_frame = tk.Frame(
            self.master, bg="#12121a", bd=0, highlightthickness=1,
            highlightbackground="#1e1e2a"
        )
        list_frame.pack(fill="both", expand=True, padx=30, pady=(6, 0))

        scrollbar = tk.Scrollbar(list_frame, troughcolor="#12121a", bg="#1e1e2a",
                                  activebackground="#2e2e3a", relief="flat", width=8)
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            font=("Courier", 10),
            bg="#12121a",
            fg="#c8c8d8",
            selectbackground="#1e2f52",
            selectforeground="#4f8ef7",
            activestyle="none",
            relief="flat",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
        )
        self.listbox.pack(fill="both", expand=True, padx=0)
        scrollbar.config(command=self.listbox.yview)

        # ── Status bar ────────────────────────────────────────────────── #
        tk.Frame(self.master, bg="#1e1e2a", height=1).pack(fill="x", padx=30, pady=(10, 0))

        status_bar = tk.Frame(self.master, bg="#0f0f13", pady=10)
        status_bar.pack(fill="x", padx=30)

        self.status_label = tk.Label(
            status_bar,
            text="Ready",
            font=("Courier", 8),
            fg="#5a5a72",
            bg="#0f0f13",
        )
        self.status_label.pack(side="left")

        tk.Label(
            status_bar,
            text="Code by Imran",
            font=("Courier", 8),
            fg="#ffffff",
            bg="#0f0f13",
        ).pack(side="right")

    # ------------------------------------------------------------------ #
    #  WIDGET HELPERS                                                      #
    # ------------------------------------------------------------------ #

    def _make_button(self, parent, text, bg, fg, hover_bg, command):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Courier", 9, "bold"),
            bg=bg,
            fg=fg,
            activebackground=hover_bg,
            activeforeground=fg,
            relief="flat",
            bd=0,
            padx=16,
            pady=9,
            cursor="hand2",
        )
        btn.bind("<Enter>", lambda e, b=btn, h=hover_bg: b.configure(bg=h))
        btn.bind("<Leave>", lambda e, b=btn, orig=bg: b.configure(bg=orig))
        return btn

    def _set_status(self, message, color="#5a5a72"):
        self.status_label.config(text=message, fg=color)
        self.master.update_idletasks()

    # ------------------------------------------------------------------ #
    #  LOGIC                                                               #
    # ------------------------------------------------------------------ #

    def select_images(self):
        file_paths = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.webp")],
        )
        added = 0
        for path in file_paths:
            if path not in self.image_paths:
                self.image_paths.append(path)
                self.listbox.insert(tk.END, f"  {os.path.basename(path)}")
                added += 1

        total = len(self.image_paths)
        self.count_label.config(text=f"{total} file{'s' if total != 1 else ''}")

        if added:
            self._set_status(f"Added {added} image{'s' if added > 1 else ''}.", "#4f8ef7")
        else:
            self._set_status("No new images added.", "#5a5a72")

    def clear_list(self):
        self.listbox.delete(0, tk.END)
        self.image_paths.clear()
        self.count_label.config(text="0 files")
        self._set_status("List cleared.", "#5a5a72")

    def convert_to_pdf(self):
        if not self.image_paths:
            messagebox.showwarning("No Images Selected", "Please select at least one image before converting.")
            return

        pdf_path = filedialog.asksaveasfilename(
            title="Save PDF As",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
        )
        if not pdf_path:
            return

        self._set_status("Converting...", "#f7c84f")
        image_list = []

        try:
            for img_path in self.image_paths:
                img = Image.open(img_path)
                if img.mode in ("RGBA", "P", "LA"):
                    img = img.convert("RGB")
                image_list.append(img)

            if image_list:
                image_list[0].save(pdf_path, save_all=True, append_images=image_list[1:])
                self._set_status(f"Saved: {os.path.basename(pdf_path)}", "#4fcf8e")
                messagebox.showinfo(
                    "Conversion Complete",
                    f"PDF successfully saved to:\n{pdf_path}",
                )
                self.clear_list()
            else:
                messagebox.showerror("Conversion Failed", "No valid images could be processed.")
                self._set_status("Conversion failed.", "#f75a5a")

        except Exception as exc:
            messagebox.showerror("Error", f"An error occurred during conversion:\n\n{exc}")
            self._set_status("Error during conversion.", "#f75a5a")


# ------------------------------------------------------------------ #
#  ENTRY POINT                                                         #
# ------------------------------------------------------------------ #

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageToPDFConverter(root)
    root.mainloop()