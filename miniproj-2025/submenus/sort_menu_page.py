from tkinter import *
from pages import *

def open_bubble_sort_visualizer():
    win = Toplevel()
    BubbleSortVisualizer(win)

def open_insertion_sort_visualizer():
    win = Toplevel()
    InsertionSort(win)

def open_merge_sort_visualizer():
    win = Toplevel()
    MergeSortVisualizer(win)

def open_selection_sort_visualizer():
    win = Toplevel()
    SelectionSortVisualizer(win)

def sort_menu():
    windowSort = Toplevel()
    windowSort.title("การเรียงลำดับข้อมูล (Sorting)")
    windowSort.attributes('-fullscreen', True)
    windowSort.configure(background="#16213e")
    windowSort.bind('<Escape>', lambda e: windowSort.destroy())

    Label(windowSort, text="เลือกวิธีการเรียงลำดับ", font=("Arial", 28, "bold"),
          fg="#00fff5", bg="#16213e").pack(pady=50)

    frame_buttons = Frame(windowSort, bg="#16213e")
    frame_buttons.pack(pady=30)

    Button(frame_buttons, text="แบบฟองสบู่ (แอนิเมชัน)\n(Bubble Sort)", font=("Arial", 16, "bold"),
           width=30, height=4, bg="#ffd32d", fg="#000000",
           command=open_bubble_sort_visualizer).pack(pady=15)

    Button(frame_buttons, text="แบบแทรก\n(Insertion Sort)", font=("Arial", 16, "bold"),
           width=30, height=4, bg="#ffd32d", fg="#000000",
           command=open_insertion_sort_visualizer).pack(pady=15)

    Button(frame_buttons, text="แบบเลือก\n(Selection Sort)", font=("Arial", 16, "bold"),
           width=30, height=4, bg="#ffd32d", fg="#000000",
           command=open_selection_sort_visualizer).pack(pady=15)

    Button(frame_buttons, text="แบบผสาน (Visualizer)\n(Merge Sort)", font=("Arial", 16, "bold"),
           width=30, height=4, bg="#ffd32d", fg="#000000",
           command=open_merge_sort_visualizer).pack(pady=15)

    frame_back = Frame(windowSort, bg="#16213e")
    frame_back.pack(pady=30)

    Button(frame_back, text="← กลับหน้าหลัก (กด Esc)", font=("Arial", 16, "bold"),
           width=30, height=3, bg="#e94560", fg="#ffffff",
           command=windowSort.destroy).pack()
