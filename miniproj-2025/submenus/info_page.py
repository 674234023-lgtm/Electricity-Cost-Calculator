from tkinter import *

def menuInfo():
    windowInfo = Toplevel()
    windowInfo.title("ผู้จัดทำ")
    windowInfo.attributes('-fullscreen', True)
    windowInfo.configure(background="#16213e")
    windowInfo.bind('<Escape>', lambda e: windowInfo.destroy())
    Label(windowInfo, text="ข้อมูลผู้จัดทำ", font=("Arial", 28, "bold"), fg="#00fff5", bg="#16213e").pack(pady=40)
    frame_info = Frame(windowInfo, bg="#0f3460", padx=60, pady=40)
    frame_info.pack(pady=20, padx=200, fill="both", expand=True)
    Label(frame_info, text="สมาชิกในกลุ่ม", font=("Arial", 20, "bold"), fg="#00fff5", bg="#0f3460").pack(pady=25)
    members = [
        "1. นายฌานทัศน์ ถีราวุฒิ 674234033", "2. นายภูศรินทร์ สุวรรณชาตรี 674234012",
        "3. นางสาวนัสมา ดาโหด 674234023", "4. นางสาวนาตาลี หมุดตะเหล็บ 674234025",
        "5. นายฮายาตซัมบี แหละตี 674234021", "6. นายอานนท์ บิลกะหลี 674234031"
    ]
    for member in members:
        Label(frame_info, text=member, font=("Arial", 16), fg="#ffffff", bg="#0f3460").pack(pady=8)
    Label(frame_info, text="\nหลักสูตรวิทยาการคอมพิวเตอร์", font=("Arial", 16, "bold"), fg="#00fff5", bg="#0f3460").pack(pady=15)
    Label(frame_info, text="มหาวิทยาลัยราชภัฏสงขลา", font=("Arial", 16, "bold"), fg="#ffffff", bg="#0f3460").pack(pady=5)
    Button(windowInfo, text="ปิด (กด Esc)", font=("Arial", 16, "bold"), width=30, height=3, bg="#e94560", fg="#ffffff", command=windowInfo.destroy).pack(pady=30)