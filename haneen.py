import tkinter as tk  
from tkinter import messagebox  
  
# وظائف المهام  
def add_task():  
    task = entry.get()  
    if task:  
        listbox.insert(tk.END, task)  
        entry.delete(0, tk.END)  
    else:  
        messagebox.showwarning("Warning", "اكتبي مهمة!")  
  
def delete_task():  
    try:  
        listbox.delete(listbox.curselection())  
    except:  
        messagebox.showwarning("Warning", "اختاري مهمة للحذف!")  
  
def save_tasks():  
    with open("tasks.txt", "w", encoding="utf-8") as f:  
        for task in listbox.get(0, tk.END):  
            f.write(task + "\n")  
    messagebox.showinfo("Saved", "تم حفظ المهام!")  
  
# تصميم النافذة  
root = tk.Tk()  
root.title("قائمة المهام")  
root.geometry("400x500")  
root.config(bg="#e0e0e0")  # خلفية فاتحة مريحة للعين  
  
# عنوان  
title = tk.Label(root, text="قائمة المهام", font=("Arial", 18, "bold"), bg="#f5d1e7", fg="#333333")  
title.pack(pady=10)  
  
# قائمة المهام  
listbox = tk.Listbox(root, font=("Arial", 14), width=25, height=12, bg="#ffffff", fg="#333333", bd=2, relief="ridge")  
listbox.pack(pady=10)  
  
# إدخال المهمة  
entry = tk.Entry(root, font=("Arial", 14), width=25, bd=2, relief="ridge")  
entry.pack(pady=5)  
  
# أزرار  
btn_frame = tk.Frame(root, bg="#e0e0e0")  
btn_frame.pack(pady=10)  
  
add_btn = tk.Button(btn_frame, text="إضافة", font=("Arial", 12), width=10, bg="#FD84E3", fg="white", command=add_task)  
add_btn.grid(row=0, column=0, padx=5)  
  
delete_btn = tk.Button(btn_frame, text="حذف", font=("Arial", 12), width=10, bg="#FD84E3", fg="white", command=delete_task)  
delete_btn.grid(row=0, column=1, padx=5)  
  
save_btn = tk.Button(btn_frame, text="حفظ", font=("Arial", 12), width=10, bg="#FD84E3", fg="white", command=save_tasks)  
save_btn.grid(row=0, column=2, padx=5)  
  
root.mainloop()