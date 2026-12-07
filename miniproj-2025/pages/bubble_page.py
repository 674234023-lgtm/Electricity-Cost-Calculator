from tkinter import *
from tkinter import messagebox

class BubbleSortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Bubble Sort Visualizer")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg="#F0F4F8")
        self.root.bind('<Escape>', lambda e: self.root.destroy())

        self.data = []
        self.rects = []
        self.texts = []
        self.i = 0
        self.j = 0
        self.sorted = False
        self.animation_step = 0

        Label(root, text="🔁 Bubble Sort แบบแอนิเมชัน", font=("Segoe UI", 22, "bold"), bg="#F0F4F8", fg="#333").pack(pady=20)
        
        input_frame = Frame(root, bg="#F0F4F8")
        input_frame.pack()
        Label(input_frame, text="กรอกตัวเลข (คั่นด้วย ,)", font=("Segoe UI", 14), bg="#F0F4F8").grid(row=0, column=0, padx=10)
        self.entry = Entry(input_frame, font=("Segoe UI", 14), width=40, justify="center")
        self.entry.grid(row=0, column=1)

        button_frame = Frame(root, bg="#F0F4F8")
        button_frame.pack(pady=10)
        self.start_btn = Button(button_frame, text="🚀 เริ่ม", font=("Segoe UI", 14), bg="#4CAF50", fg="white", command=self.start_sort)
        self.start_btn.grid(row=0, column=0, padx=10)
        self.next_btn = Button(button_frame, text="➡️ ถัดไป", font=("Segoe UI", 14), bg="#2196F3", fg="white", command=self.next_step, state="disabled")
        self.next_btn.grid(row=0, column=1, padx=10)
        self.back_btn = Button(button_frame, text="← กลับ (Esc)", font=("Segoe UI", 14), bg="#f44336", fg="white", command=self.root.destroy)
        self.back_btn.grid(row=0, column=2, padx=10)

        self.status_label = Label(root, text="กรอกตัวเลข (ไม่เกิน 10 ตัว) แล้วกด 'เริ่ม'", font=("Segoe UI", 16), bg="#F0F4F8", fg="#555")
        self.status_label.pack(pady=10)

        self.canvas = Canvas(root, width=900, height=300, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(pady=20)

    def start_sort(self):
        try:
            input_data = self.entry.get()
            if not input_data.strip():
                messagebox.showerror("❌ ข้อผิดพลาด", "กรุณาใส่ตัวเลข")
                return
            self.data = list(map(int, input_data.split(',')))
            if len(self.data) > 10:
                messagebox.showwarning("คำเตือน", "เพื่อการแสดงผลที่ดี ควรใส่ตัวเลขไม่เกิน 10 ตัว")
                self.data = self.data[:10]
            self.i = 0
            self.j = 0
            self.sorted = False
            self.animation_step = 0
            self.next_btn.config(state="normal")
            self.start_btn.config(text="🔄 เริ่มใหม่")
            self.status_label.config(text="📦 เริ่มต้นข้อมูล กด 'ถัดไป' เพื่อเริ่มเปรียบเทียบ")
            self.draw_data()
        except ValueError:
            messagebox.showerror("❌ ข้อผิดพลาด", "กรุณาใส่ตัวเลขโดยคั่นด้วย , เช่น 5,3,8,1")

    def draw_data(self):
        self.canvas.delete("all")
        self.rects = []
        self.texts = []
        box_width = 70
        spacing = 15
        total_width = len(self.data) * (box_width + spacing) - spacing
        start_x = (900 - total_width) / 2
        for idx, val in enumerate(self.data):
            x = start_x + idx * (box_width + spacing)
            y = 100
            rect = self.canvas.create_rectangle(x, y, x + box_width, y + 60, fill="#90CAF9", outline="#0D47A1", width=2)
            text = self.canvas.create_text(x + box_width / 2, y + 30, text=str(val), font=("Segoe UI", 16, "bold"))
            self.rects.append(rect)
            self.texts.append(text)
    
    def highlight(self, idx1, idx2, color="#FFEB3B"):
        for i in range(len(self.data)):
            if i >= len(self.data) - self.i:
                self.canvas.itemconfig(self.rects[i], fill="#C8E6C9")
            else:
                self.canvas.itemconfig(self.rects[i], fill="#90CAF9")
        if 0 <= idx1 < len(self.rects) and 0 <= idx2 < len(self.rects):
            self.canvas.itemconfig(self.rects[idx1], fill=color)
            self.canvas.itemconfig(self.rects[idx2], fill=color)
            self.canvas.delete("arrows")
            x1 = self.canvas.coords(self.rects[idx1])[0] + 35
            x2 = self.canvas.coords(self.rects[idx2])[0] + 35
            self.canvas.create_line(x1, 180, x2, 180, arrow=BOTH, width=3, fill="#F44336", tags="arrows")
            self.canvas.create_text((x1 + x2) / 2, 200, text="กำลังเปรียบเทียบ", font=("Segoe UI", 12), fill="#F44336", tags="arrows")

    def next_step(self):
        if self.sorted:
            self.next_btn.config(state="disabled")
            self.celebrate()
            return
        if self.i >= len(self.data) - 1:
            self.sorted = True
            self.highlight(-1,-1)
            self.next_step()
            return
        if self.j >= len(self.data) - self.i - 1:
            self.j = 0
            self.i += 1
            self.next_step()
            return
        if self.animation_step == 0:
            self.highlight(self.j, self.j + 1)
            a, b = self.data[self.j], self.data[self.j + 1]
            self.status_label.config(text=f"🤔 เปรียบเทียบ {a} กับ {b}")
            self.animation_step = 1
            return
        if self.animation_step == 1:
            a, b = self.data[self.j], self.data[self.j + 1]
            if a > b:
                self.status_label.config(text=f"🔄 สลับ {a} กับ {b}")
                self.data[self.j], self.data[self.j + 1] = b, a
                self.animate_swap(self.j, self.j + 1)
            else:
                self.status_label.config(text=f"✅ ไม่ต้องสลับ ({a} <= {b})")
            self.j += 1
            self.animation_step = 0
            if self.j >= len(self.data) - self.i - 1:
                self.status_label.config(text=f"สิ้นสุดรอบที่ {self.i+1}, กด 'ถัดไป' เพื่อเริ่มรอบใหม่")
            else:
                 self.status_label.config(text="กด 'ถัดไป' เพื่อเปรียบเทียบคู่ถัดไป")

    def animate_swap(self, idx1, idx2):
        self.next_btn.config(state="disabled")
        r1, t1 = self.rects[idx1], self.texts[idx1]
        r2, t2 = self.rects[idx2], self.texts[idx2]
        dist = self.canvas.coords(r2)[0] - self.canvas.coords(r1)[0]
        for _ in range(10):
            self.canvas.move(r1, dist/10, 0); self.canvas.move(t1, dist/10, 0)
            self.canvas.move(r2, -dist/10, 0); self.canvas.move(t2, -dist/10, 0)
            self.root.update()
            self.root.after(25)
        self.rects[idx1], self.rects[idx2] = self.rects[idx2], self.rects[idx1]
        self.texts[idx1], self.texts[idx2] = self.texts[idx2], self.texts[idx1]
        self.next_btn.config(state="normal")

    def celebrate(self):
        self.status_label.config(text="🎉 เรียงลำดับเสร็จแล้ว! 🎉", font=("Segoe UI", 20, "bold"), fg="#4CAF50")
        self.canvas.delete("arrows")
        for i in range(len(self.data)):
            self.canvas.itemconfig(self.rects[i], fill="#A5D6A7")
            self.root.update()
            self.root.after(50)
        self.canvas.create_text(450, 50, text="✅ เสร็จเรียบร้อย!", font=("Segoe UI", 32, "bold"), fill="#FF5722")