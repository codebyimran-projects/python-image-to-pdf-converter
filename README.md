# Image to PDF Converter

A lightweight desktop utility built with Python and Tkinter that converts multiple images into a single PDF document. Features a clean, dark-themed interface with real-time status feedback.

---

## Features

- Select multiple images in a single dialog (JPG, JPEG, PNG, BMP, TIFF, WEBP)
- Duplicate file detection — the same image cannot be added twice
- Live file counter showing the number of images queued
- Color-coded status bar for feedback (ready, processing, success, error)
- Handles transparent images by converting RGBA, P, and LA modes to RGB before saving
- Clear list button to reset the queue without restarting the app
- Professional dark UI with hover-interactive buttons

---

## Screenshots

> Add screenshots here after running the app.

---

## Requirements

- Python 3.8 or higher
- [Pillow](https://python-pillow.org/)

---

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/image-to-pdf-converter.git
cd image-to-pdf-converter
```

**2. Install dependencies**

```bash
pip install Pillow
```

**3. Run the application**

```bash
python main.py
```

---

## Usage

1. Launch the app by running `main.py`
2. Click **SELECT IMAGES** to open the file picker and choose one or more image files
3. Review the selected files in the list panel
4. Click **CONVERT TO PDF** and choose where to save the output PDF
5. The status bar will confirm when the PDF has been saved successfully
6. Use **CLEAR LIST** at any time to reset the queue

---

## Supported Image Formats

| Format | Extension |
|--------|-----------|
| JPEG   | `.jpg`, `.jpeg` |
| PNG    | `.png` |
| Bitmap | `.bmp` |
| TIFF   | `.tiff` |
| WebP   | `.webp` |

---

## Project Structure

```
image-to-pdf-converter/
├── main.py        # Application entry point and full source code
├── README.md      # Project documentation
└── requirements.txt
```

---

## Dependencies

```
Pillow>=9.0.0
```

Create a `requirements.txt` with the above content or generate it via:

```bash
pip freeze > requirements.txt
```

---

## License

This project is open source and available under the [MIT License](LICENSE).

---

## Author

**Code by Imran**
