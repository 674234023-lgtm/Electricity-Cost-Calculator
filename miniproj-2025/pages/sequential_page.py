from tkinter import *
from tkinter import messagebox

class SequentialSearchVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sequential Search")
        self.root.attributes('-fullscreen', True)
        self.root.configure(background="#0f3460")
        self.root.bind('<Escape>', lambda e: self.root.destroy())

        Label(self.root, text="การค้นหาข้อมูลแบบลำดับ", font=("Arial", 28, "bold"), fg="#00fff5", bg="#0f3460").pack(pady=40)

        frame_input = Frame(self.root, bg="#16213e", padx=30, pady=30)
        frame_input.pack(pady=20, padx=50, fill="x")

        Label(frame_input, text="ใส่ชุดข้อมูล:", font=("Arial", 16), fg="#ffffff", bg="#16213e").grid(row=0, column=0, sticky="w", pady=10, padx=5)
        self.txtData = Entry(frame_input, font=("Arial", 16), width=50)
        self.txtData.grid(row=0, column=1, pady=10, padx=5)
        Label(frame_input, text="(คั่นด้วยเว้นวรรค)", font=("Arial", 12), fg="#aaaaaa", bg="#16213e").grid(row=1, column=1, sticky="w", padx=5)

        Label(frame_input, text="ค่าที่ต้องการค้นหา:", font=("Arial", 16), fg="#ffffff", bg="#16213e").grid(row=2, column=0, sticky="w", pady=10, padx=5)
        self.txtSearch = Entry(frame_input, font=("Arial", 16), width=20)
        self.txtSearch.grid(row=2, column=1, sticky="w", pady=10, padx=5)

        frame_result = Frame(self.root, bg="#16213e", padx=30, pady=20)
        frame_result.pack(pady=20, padx=50, fill="x")
        
        Label(frame_result, text="ผลลัพธ์:", font=("Arial", 16, "bold"), fg="#ffffff", bg="#16213e").pack(side=LEFT, padx=5)
        self.txtResult = Entry(frame_result, font=("Arial", 16), width=50, fg="#00FF37", bg="#101010", state='readonly')
        self.txtResult.pack(side=LEFT, padx=5, fill="x", expand=True)

        frame_buttons = Frame(self.root, bg="#0f3460")
        frame_buttons.pack(pady=30)

        Button(frame_buttons, text="🔍 ค้นหา", font=("Arial", 16, "bold"), fg="#000000", bg="#4ecca3", width=15, height=2, command=self.search_data).pack(side=LEFT, padx=15)
        Button(frame_buttons, text="🗑️ ล้างข้อมูล", font=("Arial", 16, "bold"), fg="#FFFFFF", bg="#d58802", width=15, height=2, command=self.reset_data).pack(side=LEFT, padx=15)
        Button(frame_buttons, text="← กลับ (Esc)", font=("Arial", 16, "bold"), fg="#FFFFFF", bg="#e94560", width=15, height=2, command=self.root.destroy).pack(side=LEFT, padx=15)

    def sequential_search(self, arr, target):
        for i in range(len(arr)):
            if arr[i] == target:
                return i
        return -1

    def search_data(self):
        try:
            data_str = self.txtData.get().strip()
            target_str = self.txtSearch.get().strip()
            
            if not data_str or not target_str:
                messagebox.showwarning("คำเตือน", "กรุณากรอกข้อมูลให้ครบถ้วน")
                return
            
            data = list(map(int, data_str.split()))
            target = int(target_str)
            
            result = self.sequential_search(data, target)
            
            self.txtResult.config(state='normal')
            self.txtResult.delete(0, END)
            if result != -1:
                self.txtResult.insert(0, f"พบที่ตำแหน่ง index = {result} (ลำดับที่ {result + 1})")
            else:
                self.txtResult.insert(0, f"ไม่พบ {target} ในรายการ")
            self.txtResult.config(state='readonly')
                
        except ValueError:
            messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกตัวเลขเท่านั้น (คั่นด้วยช่องว่าง)")

    def reset_data(self):
        self.txtData.delete(0, END)
        self.txtSearch.delete(0, END)
        self.txtResult.config(state='normal')
        self.txtResult.delete(0, END)
        self.txtResult.config(state='readonly')