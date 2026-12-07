from tkinter import *
from tkinter import messagebox, scrolledtext
from collections import deque

class MergeSortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Merge Sort Step-by-Step")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg="#1a1a2e")
        self.root.bind('<Escape>', lambda e: self.root.destroy())

        self.MAX_DISPLAY_LEVELS = 7
        self.animation_queue = deque()
        self.current_list_state = []
        self.history_stack = []

        Label(self.root, text="Merge Sort Step-by-Step", font=("Arial", 28, "bold"), fg="#00fff5", bg="#1a1a2e").pack(pady=20)

        control_frame = Frame(self.root, bg="#0f3460", padx=15, pady=10)
        control_frame.pack(fill='x', pady=5, padx=20)
        Label(control_frame, text="ใส่ตัวเลข:", font=('Arial', 14, 'bold'), bg="#0f3460", fg="white").pack(side=LEFT, padx=5)
        self.input_entry = Entry(control_frame, width=40, font=('Courier New', 14), bg="#333", fg="white", insertbackground="white")
        self.input_entry.insert(0, "7, 2, 9, 4, 1, 8, 3, 6")
        self.input_entry.pack(side=LEFT, padx=10, expand=True, fill='x')

        button_frame_controls = Frame(control_frame, bg="#0f3460")
        button_frame_controls.pack(side=RIGHT)
        self.start_button = Button(button_frame_controls, text="▶️ เริ่ม/เตรียมขั้นตอน", font=('Arial', 12, 'bold'), bg="#4CAF50", fg="white", command=self.start_sorting)
        self.start_button.pack(side=LEFT, padx=5)
        self.next_button = Button(button_frame_controls, text="⏭️ ขั้นตอนถัดไป", font=('Arial', 12, 'bold'), state=DISABLED, command=self.next_step_handler)
        self.next_button.pack(side=LEFT, padx=5)
        self.back_button = Button(button_frame_controls, text="⏮️ ย้อนกลับ", state=DISABLED, font=('Arial', 12, 'bold'), command=self.back_step_handler)
        self.back_button.pack(side=LEFT, padx=5)
        self.exit_button = Button(button_frame_controls, text="← กลับ (Esc)", font=('Arial', 12, 'bold'), bg="#e94560", fg="white", command=self.root.destroy)
        self.exit_button.pack(side=LEFT, padx=5)
        
        main_body = Frame(self.root, bg="#1a1a2e")
        main_body.pack(pady=10, padx=20, fill="both", expand=True)

        left_pane = Frame(main_body, bg="#1a1a2e")
        left_pane.pack(side=LEFT, fill="both", expand=True, padx=(0, 5))
        Label(left_pane, text="โครงสร้างการแบ่งและรวม (Level Display):", font=('Arial', 14, 'bold'), fg="#00fff5", bg="#1a1a2e").pack(pady=(5, 0))
        structure_frame = Frame(left_pane, bg="#2c2c2e", padx=10, pady=10)
        structure_frame.pack(pady=5, fill="both", expand=True)
        self.display_frames = []
        for i in range(self.MAX_DISPLAY_LEVELS):
            level_frame = Frame(structure_frame, bg="#3c3c3e", pady=3)
            level_frame.pack(fill='x', padx=5, pady=2)
            self.display_frames.append(level_frame)
        
        right_pane = Frame(main_body, bg="#1a1a2e")
        right_pane.pack(side=RIGHT, fill="both", expand=True, padx=(5, 0))
        Label(right_pane, text="บันทึกขั้นตอน:", font=('Arial', 14, 'bold'), fg="#00fff5", bg="#1a1a2e").pack(pady=(5, 0))
        self.log_area = scrolledtext.ScrolledText(right_pane, width=70, height=15, padx=10, pady=10, bg="#2c2c2e", fg="white", insertbackground="white")
        self.log_area.pack(padx=10, pady=5, fill='both', expand=True)
        self.configure_tags(self.log_area)

        self.result_var = StringVar(value="สถานะ: รอการดำเนินการ")
        result_label = Label(self.root, textvariable=self.result_var, font=('Arial', 16, 'bold'), fg="#ffd32d", bg="#1a1a2e")
        result_label.pack(pady=10)

    def configure_tags(self, log_widget):
        log_widget.tag_configure("divide", foreground="#89C4F4", font=('Courier New', 10, 'bold'))
        log_widget.tag_configure("merge", foreground="#87D37C", font=('Courier New', 10, 'bold'))
        log_widget.tag_configure("base", foreground="#F5D76E", font=('Courier New', 10))
        log_widget.tag_configure("result", foreground="#F64747", font=('Arial', 11, 'bold'))
        log_widget.tag_configure("compare", foreground="#F9BF3B", font=('Courier New', 10, 'bold'))
        log_widget.tag_configure("normal", foreground="white", font=('Courier New', 10))

    def log_step(self, message, tag):
        self.log_area.config(state=NORMAL)
        self.log_area.insert(END, message + "\n", tag)
        self.log_area.see(END)
        self.log_area.config(state=DISABLED)

    def display_level_state(self, frame, arr, level, action, highlight_range=None):
        if level >= self.MAX_DISPLAY_LEVELS: return
        for widget in frame.winfo_children(): widget.destroy()
        
        level_label = Label(frame, text=f"L{level} ({action}): ", font=('Arial', 10, 'bold'), bg="#3c3c3e", fg="white")
        level_label.pack(side=LEFT, padx=5)

        for i, val in enumerate(arr):
            is_highlighted = highlight_range and (highlight_range[0] <= i < highlight_range[1])
            bg_color = "#1f1f1f"
            if action == "DIVIDE": bg_color = "#1F4788" if is_highlighted else "#1f1f1f"
            elif action == "MERGE": bg_color = "#26A65B" if is_highlighted else "#1f1f1f"
            elif action == "BASE": bg_color = "#F7CA18"
            
            relief_style = RAISED if is_highlighted else FLAT
            item_label = Label(frame, text=str(val), font=('Courier New', 12), bg=bg_color, fg="white", padx=5, pady=2, relief=relief_style, borderwidth=1)
            item_label.pack(side=LEFT, padx=1)

    def mergeSort_record(self, arr, global_start_index=0, level=0):
        if len(arr) <= 1:
            if arr:
                self.animation_queue.append({"action": "BASE", "arr": arr[:], "level": level, "log": f"BASE 🟡 [L{level}]: Case ฐาน: {arr} (เรียงแล้ว)", "range": (global_start_index, global_start_index + 1)})
            return arr
        
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        self.animation_queue.append({"action": "DIVIDE", "arr": L, "level": level + 1, "log": f"DIVIDE 🟦 [L{level}]: แบ่ง {arr} -> L:{L}", "range": (global_start_index, global_start_index + mid)})
        sorted_L = self.mergeSort_record(L, global_start_index, level + 1)
        
        self.animation_queue.append({"action": "DIVIDE", "arr": R, "level": level + 1, "log": f"DIVIDE 🟦 [L{level}]: แบ่ง {arr} -> R:{R}", "range": (global_start_index + mid, global_start_index + mid + len(R))})
        sorted_R = self.mergeSort_record(R, global_start_index + mid, level + 1)

        i = j = k = 0
        merged_arr = arr[:]
        
        while i < len(sorted_L) and j < len(sorted_R):
            if sorted_L[i] < sorted_R[j]:
                merged_arr[k] = sorted_L[i]; i += 1
            else:
                merged_arr[k] = sorted_R[j]; j += 1
            k += 1
        while i < len(sorted_L): merged_arr[k] = sorted_L[i]; i += 1; k += 1
        while j < len(sorted_R): merged_arr[k] = sorted_R[j]; j += 1; k += 1
        
        self.animation_queue.append({"action": "MERGE", "arr": merged_arr, "level": level, "log": f"MERGE 🟩 [L{level}]: รวม L:{sorted_L}, R:{sorted_R} -> {merged_arr}", "range": (global_start_index, global_start_index + len(arr)), "full_state_slice": merged_arr})
        return merged_arr

    def start_sorting(self):
        try:
            input_text = self.input_entry.get()
            data_list = [int(s.strip()) for s in input_text.replace(',', ' ').split() if s.strip()]
            if not 1 <= len(data_list) <= 32:
                messagebox.showwarning("คำเตือน", "กรุณากรอกตัวเลข 1 ถึง 32 ตัว")
                return
        except ValueError:
            messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกตัวเลขคั่นด้วยช่องว่างหรือคอมม่าเท่านั้น")
            return

        self.log_area.config(state=NORMAL); self.log_area.delete(1.0, END); self.log_area.config(state=DISABLED)
        self.result_var.set("สถานะ: กำลังเตรียมขั้นตอน...")
        self.current_list_state = data_list[:]
        self.history_stack.clear()
        self.animation_queue.clear()

        for frame in self.display_frames:
            for widget in frame.winfo_children(): widget.destroy()
        
        # Create a copy to sort, original is kept in self.current_list_state
        temp_list = data_list[:]
        self.mergeSort_record(temp_list)
        
        self.log_step("--- เตรียมขั้นตอนเรียบร้อย ---", "normal")
        self.log_step(f"รายการเริ่มต้น: {data_list}", "normal")
        self.display_level_state(self.display_frames[0], self.current_list_state, 0, "START", (0, len(self.current_list_state)))

        self.next_button.config(state=NORMAL)
        self.back_button.config(state=DISABLED)
        self.result_var.set("สถานะ: พร้อมเริ่ม, กด 'ขั้นตอนถัดไป'")

    def next_step_handler(self):
        if not self.animation_queue:
            self.next_button.config(state=DISABLED)
            self.back_button.config(state=DISABLED)
            self.log_step("\n--- สิ้นสุด Merge Sort ---", "normal")
            self.log_step(f"✅ รายการที่เรียงแล้ว: {self.current_list_state}", "result")
            self.result_var.set(f"เสร็จสิ้น! รายการที่เรียงแล้ว: {self.current_list_state}")
            # Final display
            self.display_level_state(self.display_frames[0], self.current_list_state, 0, "DONE", (0, len(self.current_list_state)))
            return

        current_full_state_before = self.current_list_state[:]
        current_log_before = self.log_area.get(1.0, END)
        self.history_stack.append({'log': current_log_before, 'state': current_full_state_before})

        self.back_button.config(state=NORMAL)

        step = self.animation_queue.popleft()
        arr, level, action = step["arr"], step["level"], step["action"]
        log_msg, range_info = step["log"], step["range"]

        self.log_step(log_msg, action.lower())
        
        if "full_state_slice" in step:
             self.current_list_state[range_info[0]:range_info[1]] = step["full_state_slice"]

        # Display on main level 0
        self.display_level_state(self.display_frames[0], self.current_list_state, 0, "CURRENT", range_info)
        # Display on specific level
        if level > 0:
            self.display_level_state(self.display_frames[level], arr, level, action, (0, len(arr)))

        self.root.update_idletasks()

    def back_step_handler(self):
        if not self.history_stack:
            self.back_button.config(state=DISABLED)
            return
        
        messagebox.showinfo("ย้อนกลับ", "ฟังก์ชันย้อนกลับแบบสมบูรณ์ยังไม่รองรับในเวอร์ชันนี้\nจะทำการรีเซ็ตไปยังสถานะเริ่มต้น")
        self.start_sorting()