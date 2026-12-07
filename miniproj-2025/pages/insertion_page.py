from tkinter import *
from tkinter import messagebox

class InsertionSort:
    def __init__(self, root):
        self.root = root
        self.root.title("Insertion Sort")
        self.root.attributes('-fullscreen', True)
        self.root.configure(background="#0f3460")
        self.root.bind('<Escape>', lambda e: self.root.destroy())   

        Label(self.root, text="การจัดเรียงข้อมูลแบบแทรก", font=("Arial", 28, "bold"), fg="#00fff5", bg="#0f3460").pack(pady=40)

        frame_input = Frame(self.root, bg="#16213e", padx=30, pady=30)
        frame_input.pack(pady=20, padx=50, fill="x")

        Label(frame_input, text="ใส่ชุดข้อมูล:", font=("Arial", 16), fg="#ffffff", bg="#16213e").grid(row=0, column=0, sticky="w", pady=10, padx=5)
        self.txtData = Entry(frame_input, font=("Arial", 16), width=50)
        self.txtData.grid(row=0, column=1, pady=10, padx=5)
        Label(frame_input, text="(คั่นด้วยเว้นวรรค)", font=("Arial", 12), fg="#aaaaaa", bg="#16213e").grid(row=1, column=1, sticky="w", padx=5)

        frame_result = Frame(self.root, bg="#16213e", padx=30, pady=20)
        frame_result.pack(pady=20, padx=50, fill="x")
        
        Label(frame_result, text="ผลลัพธ์:", font=("Arial", 16, "bold"), fg="#ffffff", bg="#16213e").pack(side=LEFT, padx=5)
        self.txtResult = Entry(frame_result, font=("Arial", 16), width=50, fg="#00FF37", bg="#101010", state='readonly')
        self.txtResult.pack(side=LEFT, padx=5, fill="x", expand=True)

        frame_buttons = Frame(self.root, bg="#0f3460")
        frame_buttons.pack(pady=30)

        Button(frame_buttons, text="▶️ จัดเรียง", font=("Arial", 16, "bold"), fg="#000000", bg="#4ecca3", width=15, height=2, command=self.start_sort).pack(side=LEFT, padx=15)
        Button(frame_buttons, text="🗑️ ล้างข้อมูล", font=("Arial", 16, "bold"), fg="#FFFFFF", bg="#d58802", width=15, height=2, command=self.reset_data).pack(side=LEFT, padx=15)
        Button(frame_buttons, text="← กลับ (Esc)", font=("Arial", 16, "bold"), fg="#FFFFFF", bg="#e94560", width=15, height=2, command=self.root.destroy).pack(side=LEFT, padx=15)
        
    def start_sort(self):
        try:
            input_data = self.txtData.get()
            # แปลงข้อมูลเป็น list ของตัวเลข
            arr = [int(x) for x in input_data.split()]
            
            # เริ่มการจัดเรียงแบบ Insertion Sort
            for i in range(1, len(arr)):
                key = arr[i]
                j = i - 1
                while j >= 0 and arr[j] > key:
                    arr[j + 1] = arr[j]
                    j -= 1
                arr[j + 1] = key

            # แสดงผลลัพธ์
            self.txtResult.config(state='normal')
            self.txtResult.delete(0, END)
            self.txtResult.insert(0, " ".join(map(str, arr)))
            self.txtResult.config(state='readonly')

        except ValueError:
            messagebox.showerror("❌ ข้อผิดพลาด", "กรุณาใส่ตัวเลขที่ถูกต้อง คั่นด้วยช่องว่างเท่านั้น")

    def reset_data(self):
        self.txtData.delete(0, END)
        self.txtResult.config(state='normal')
        self.txtResult.delete(0, END)
        self.txtResult.config(state='readonly')