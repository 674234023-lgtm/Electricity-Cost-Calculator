from tkinter import *
from tkinter import messagebox

class SelectionSortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Selection Sort")
        self.root.attributes('-fullscreen', True)
        self.root.configure(background="#0f3460")
        self.root.bind('<Escape>', lambda e: self.root.destroy())

        self.selected_numbers = []

        Label(self.root, text="Selection Sort แบบเลือก", font=("Arial", 28, "bold"), fg="#00fff5", bg="#0f3460").pack(pady=30)

        # Display for selected numbers
        self.number_display = Label(self.root, text="ตัวเลขที่เลือก: []", font=("Courier", 18), bg="#16213e", fg="white", pady=10)
        self.number_display.pack(pady=10, padx=50, fill='x')

        # Frame for number buttons
        button_frame = Frame(self.root, bg="#0f3460")
        button_frame.pack(pady=15)

        for i in range(1, 10):
            btn = Button(button_frame, text=str(i), font=("Arial", 20, "bold"), width=5, height=2, 
                         bg="#1a1a2e", fg="#00fff5",
                         command=lambda n=i: self.add_number(n))
            btn.grid(row=(i - 1) // 3, column=(i - 1) % 3, padx=10, pady=10)

        # Display for result
        self.output_label = Label(self.root, text="", font=("Courier", 18, "bold"), bg="#16213e", fg="#4ecca3", pady=10)
        self.output_label.pack(pady=10, padx=50, fill='x')

        action_frame = Frame(self.root, bg="#0f3460")
        action_frame.pack(pady=20)

        Button(action_frame, text="เรียงลำดับ 🐬", font=("Arial", 16, "bold"), bg="#ffd32d", fg="black", width=15, height=2, command=self.sort_numbers).pack(side=LEFT, padx=15)
        Button(action_frame, text="รีเซ็ต 🐾", font=("Arial", 16, "bold"), bg="#e94560", fg="white", width=15, height=2, command=self.reset_fields).pack(side=LEFT, padx=15)
        Button(action_frame, text="← กลับ (Esc)", font=("Arial", 16, "bold"), bg="#ff6b81", fg="white", width=15, height=2, command=self.root.destroy).pack(side=LEFT, padx=15)

    def selection_sort(self, arr):
        for i in range(len(arr)):
            min_idx = i
            for j in range(i + 1, len(arr)):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr

    def add_number(self, n):
        self.selected_numbers.append(n)
        self.update_display()

    def update_display(self):
        display_text = "ตัวเลขที่เลือก: " + " ".join(map(str, self.selected_numbers))
        self.number_display.config(text=display_text)

    def sort_numbers(self):
        if not self.selected_numbers:
            messagebox.showwarning("ไม่มีข้อมูล", "กรุณากดปุ่มเลือกตัวเลขก่อนค่ะ")
            return
        
        sorted_list = self.selection_sort(self.selected_numbers.copy())
        result_text = f"ผลลัพธ์สุดท้าย: " + " ".join(map(str, sorted_list))
        self.output_label.config(text=result_text)

    def reset_fields(self):
        self.selected_numbers.clear()
        self.number_display.config(text="ตัวเลขที่เลือก: []")
        self.output_label.config(text="")