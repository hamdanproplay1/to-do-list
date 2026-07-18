import tkinter as tk 

window = tk.Tk() 
window.title("To do list")
window.geometry("600x400")
window.resizable(False,False)
window.configure(bg="#ffffff")


def add():
    entry_value = entry.get()
    if entry_value != "":
        list.insert(tk.END,entry_value)
    
        
def remove():
    selection = list.curselection()
    list.delete(selection)


def clear():
    list.delete(0,tk.END)


label = tk.Label(window,text="Whats your next task?",bg="white")
label.pack()

entry = tk.Entry(window,font=("Arial",15),background="#8ab1db",)
entry.pack()

add_btn = tk.Button(window,command=add,text="+",font=("Arial",12),bg="#4c57e9",fg="#08fe00")
add_btn.place(x=400,y=23)

scroll = tk.Scrollbar(window,orient=tk.VERTICAL)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

list = tk.Listbox(window,font=("Arial",12),width=50,height=60,yscrollcommand=scroll)
list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scroll.config(command=list.yview)

remove_btn = tk.Button(window,command=remove,text="-",font=("Arial",12),bg="#4c57e9",fg="#08fe00")
remove_btn.place(x=435,y=23)

clear_btn = tk.Button(window,command=clear,text="Clear all",font=("Arial",12),bg="#4c57e9",fg="#08fe00")
clear_btn.place(x=470,y=23)

window.mainloop()