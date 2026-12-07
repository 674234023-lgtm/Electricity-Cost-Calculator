from tkinter import *
from tkinter import messagebox
from submenus.sort_menu_page import sort_menu
from submenus.search_menu_page import search_menu
from submenus.info_page import menuInfo

def menuExit():
    if messagebox.askokcancel("ออกจากโปรแกรม", "คุณต้องการออกจากโปรแกรมหรือไม่?"):
        window.destroy()

window = Tk()
window.title("โปรแกรม Sorting & Searching")
window.attributes('-fullscreen', True)
window.configure(background="#1a1a2e")

Label(window, text="โปรแกรม Sorting & Searching", font=("Arial", 32, "bold"), fg="#00fff5", bg="#1a1a2e").pack(pady=50)
Label(window, text="เลือกเมนูที่ต้องการใช้งาน", font=("Arial", 18), fg="#ffffff", bg="#1a1a2e").pack(pady=10)

frame_main = Frame(window, bg="#1a1a2e")
frame_main.pack(pady=40)
Button(frame_main, text="📊 การเรียงลำดับข้อมูล\n(Sorting)", font=("Arial", 18, "bold"), width=28, height=5, bg="#ffd32d", fg="#000000", activebackground="#ffed4e", command=sort_menu).grid(row=0, column=0, padx=20, pady=20)
Button(frame_main, text="🔍 การค้นหาข้อมูล\n(Searching)", font=("Arial", 18, "bold"), width=28, height=5, bg="#4ecca3", fg="#000000", activebackground="#6fffb0", command=search_menu).grid(row=0, column=1, padx=20, pady=20)
Button(frame_main, text="👤 ผู้จัดทำ", font=("Arial", 18, "bold"), width=28, height=5, bg="#a29bfe", fg="#000000", activebackground="#b4aeff", command=menuInfo).grid(row=1, column=0, padx=20, pady=20)
Button(frame_main, text="❌ ออกจากโปรแกรม", font=("Arial", 18, "bold"), width=28, height=5, bg="#e94560", fg="#ffffff", activebackground="#ff6b81", command=menuExit).grid(row=1, column=1, padx=20, pady=20)

def exit_fullscreen():
    window.attributes('-fullscreen', False)
    window.geometry("1280x720")
window.bind('<Escape>', exit_fullscreen)

Label(window, text="กด Escape เพื่อออกจากโหมดเต็มจอ", font=("Arial", 11), fg="#888888", bg="#1a1a2e").pack(side=BOTTOM, pady=15)
Label(window, text="© 2025 Computer Science Program - Songkhla Rajabhat University", font=("Arial", 10), fg="#666666", bg="#1a1a2e").pack(side=BOTTOM, pady=5)

window.mainloop()