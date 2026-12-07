from tkinter import *
from tkinter import messagebox
from tkinter import scrolledtext

class BinarySearchVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Binary Search")
        self.root.attributes('-fullscreen', True)
        self.root.configure(background="#0f3460")
        self.root.bind('<Escape>', lambda e: self.root.destroy())

        Label(self.root, text="โปรแกรมค้นหาข้อมูลด้วย Binary Search",
              font=("Arial", 28, "bold"), fg="#00fff5", bg="#0f3460").pack(pady=30)

        frame_input = Frame(self.root, bg="#16213e", padx=30, pady=30)
        frame_input.pack(pady=20, padx=50, fill="x")

        Label(frame_input, text="อาร์เรย์ (ต้องเรียงลำดับแล้ว):", font=("Arial", 14, "bold"),
              fg="#ffffff", bg="#16213e").grid(row=0, column=0, sticky="w", pady=10)

        self.array_var = StringVar()
        Entry(frame_input, font=("Arial", 14), textvariable=self.array_var,
              width=60).grid(row=0, column=1, pady=10, padx=15)

        Label(frame_input, text="(คั่นด้วยเครื่องหมาย , หรือ เว้นวรรค)",
              font=("Arial", 11), fg="#aaaaaa", bg="#16213e").grid(row=1, column=1, sticky="w", padx=15)

        Label(frame_input, text="ค่าที่ค้นหา:", font=("Arial", 14, "bold"),
              fg="#ffffff", bg="#16213e").grid(row=2, column=0, sticky="w", pady=10)

        self.target_var = StringVar()
        Entry(frame_input, font=("Arial", 14), textvariable=self.target_var,
              width=25).grid(row=2, column=1, sticky="w", pady=10, padx=15)

        frame_buttons = Frame(self.root, bg="#0f3460")
        frame_buttons.pack(pady=15)

        Button(frame_buttons, text="🔍 ค้นหา", font=("Arial", 14, "bold"),
               width=15, height=2, bg="#4ecca3", fg="#000000",
               command=self.btSearch).pack(side=LEFT, padx=10)

        Button(frame_buttons, text="🗑️ ล้างข้อมูล", font=("Arial", 14, "bold"),
               width=15, height=2, bg="#e94560", fg="#ffffff",
               command=self.btClear).pack(side=LEFT, padx=10)

        Button(frame_buttons, text="← กลับ (Esc)", font=("Arial", 14, "bold"),
               width=15, height=2, bg="#ff6b81", fg="#ffffff",
               command=self.root.destroy).pack(side=LEFT, padx=10)

        Label(self.root, text="ผลลัพธ์:", font=("Arial", 14, "bold"),
              fg="#ffffff", bg="#0f3460").pack(anchor="w", padx=50, pady=10)

        self.result_text = scrolledtext.ScrolledText(self.root, width=110, height=25,
                                               font=("Courier", 12), bg="#1a1a2e",
                                               fg="#00fff5", insertbackground="#00fff5")
        self.result_text.pack(padx=50, pady=10, fill="both", expand=True)
    
    def binary_search_detailed(self, arr, target):
        left = 0
        right = len(arr) - 1
        steps = 0
        output = []

        output.append("🎯 Binary Search - การค้นหาแบบทวิภาค")
        output.append(f"📊 อาร์เรย์ที่ใช้ค้นหา: {arr}")
        output.append(f"🔍 ค่าที่ต้องการค้นหา: {target}")
        output.append("=" * 70)

        while left <= right:
            steps += 1
            mid = (left + right) // 2

            output.append(f"\n🔄 รอบที่ {steps}:")
            output.append(f"  📍 ช่วงที่พิจารณา: index [{left} ถึง {right}]")
            output.append(f"  📋 ค่าในช่วง: {arr[left:right+1]}")
            output.append(f"  🎯 คำนวณจุดกึ่งกลาง: mid = ({left} + {right}) // 2 = {mid}")
            output.append(f"  🔢 ค่าที่ตำแหน่งกลาง (arr[{mid}]): {arr[mid]}")

            if arr[mid] == target:
                output.append(f"  ✅ พบข้อมูล! {arr[mid]} == {target}")
                output.append("=" * 70)
                output.append(f"🎉 สรุป: พบ {target} ที่ตำแหน่ง (index) {mid}")
                output.append(f"⏱️  จำนวนรอบที่ใช้เปรียบเทียบ: {steps} รอบ")
                return mid, output

            elif arr[mid] < target:
                output.append(f"  ⬆️  {arr[mid]} < {target} (ค่าที่หาน้อยกว่า)")
                output.append(f"  💡 จึงต้องค้นหาในช่วงข้อมูลฝั่งขวา")
                output.append(f"  ➡️  ปรับค่า left = {mid} + 1 = {mid + 1}")
                left = mid + 1

            else: # arr[mid] > target
                output.append(f"  ⬇️  {arr[mid]} > {target} (ค่าที่หามากกว่า)")
                output.append(f"  💡 จึงต้องค้นหาในช่วงข้อมูลฝั่งซ้าย")
                output.append(f"  ⬅️  ปรับค่า right = {mid} - 1 = {mid - 1}")
                right = mid - 1

        output.append(f"\n❌ จบการค้นหาเพราะ left ({left}) > right ({right})")
        output.append("=" * 70)
        output.append(f"😞 สรุป: ไม่พบข้อมูล {target} ในอาร์เรย์")
        output.append(f"⏱️  จำนวนรอบที่ใช้เปรียบเทียบ: {steps} รอบ")

        return -1, output

    def btSearch(self):
        try:
            if self.array_var.get().strip() == "":
                messagebox.showwarning("คำเตือน", "กรุณาป้อนข้อมูลในช่องอาร์เรย์")
                return
            if self.target_var.get().strip() == "":
                messagebox.showwarning("คำเตือน", "กรุณาป้อนค่าที่ต้องการค้นหา")
                return

            array_str = self.array_var.get()
            arr = [int(x.strip()) for x in array_str.replace(',', ' ').split() if x.strip()]

            if arr != sorted(arr):
                messagebox.showerror("ข้อผิดพลาด", "Binary Search ต้องการอาร์เรย์ที่เรียงลำดับแล้วเท่านั้น!")
                return

            target = int(self.target_var.get())

            position, output_lines = self.binary_search_detailed(arr, target)

            self.result_text.delete(1.0, END)
            self.result_text.insert(1.0, "\n".join(output_lines))

        except ValueError:
            messagebox.showerror("ข้อผิดพลาด", "กรุณาป้อนข้อมูลเป็นตัวเลขเท่านั้น")

    def btClear(self):
        self.array_var.set("")
        self.target_var.set("")
        self.result_text.delete(1.0, END)