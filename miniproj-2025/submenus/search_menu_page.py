from tkinter import *
from pages import *

def open_sequential_search():
    windowSeq = Toplevel()
    app = SequentialSearchVisualizer(windowSeq)

def open_binary_search():
    windowBS = Toplevel()
    app = BinarySearchVisualizer(windowBS)

def search_menu():
    windowSearch = Toplevel()
    windowSearch.title("การค้นหาข้อมูล (Searching)")
    windowSearch.attributes('-fullscreen', True)
    windowSearch.configure(background="#16213e")
    windowSearch.bind('<Escape>', lambda e: windowSearch.destroy())
    Label(windowSearch, text="เลือกวิธีการค้นหา", font=("Arial", 28, "bold"), fg="#00fff5", bg="#16213e").pack(pady=50)
    frame_buttons = Frame(windowSearch, bg="#16213e")
    frame_buttons.pack(pady=30)
    Button(frame_buttons, text="แบบลำดับ\n(Sequential Search)", font=("Arial", 16, "bold"), width=30, height=4, bg="#4ecca3", fg="#000000", command=open_sequential_search).pack(pady=15)
    Button(frame_buttons, text="แบบทวิภาค\n(Binary Search)", font=("Arial", 16, "bold"), width=30, height=4, bg="#4ecca3", fg="#000000", command=open_binary_search).pack(pady=15)
    frame_back = Frame(windowSearch, bg="#16213e")
    frame_back.pack(pady=30)
    Button(frame_back, text="← กลับหน้าหลัก (กด Esc)", font=("Arial", 16, "bold"), width=30, height=3, bg="#e94560", fg="#ffffff", command=windowSearch.destroy).pack()