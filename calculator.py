import tkinter as tk

expr="0"

def set_display(text):
   "Screen display update"
   display.config(text=text)
   

def pressnum(ch):#for button
    global expr
    if expr=="0":
        expr=ch
    else:
     expr+=ch
    set_display(expr)

def ends_w_operator():
   return len(expr)>0 and expr[-1] in "+-x/"

def pressop(op):
   global expr


   if expr=="0":
      if op=="-":
         expr="-"
         set_display(expr)
      return None
   
   if ends_w_operator():
      expr = expr[:-1]+op
   else:
    expr += op
   set_display(expr)

def to_python_math(s):
   s= s.replace("x","*")
   s= s.replace("÷","/")

   parts=s.split('%')
   if len(parts) > 1:
        s = ""  # we'll rebuild it cleanly
        for i, p in enumerate(parts):
            s += p
            # --- If NOT the last part ---
            if i < len(parts) - 1:
                s += "/100"  # % ကို /100 နဲ့ ပြောင်းမယ်
   return s


#equal function
def equal():
   global expr
   try:
       result =str(eval(to_python_math(expr)))
       expr=result
       set_display(result)
   except Exception:
      set_display("error")
      expr="0"

def press_clear():
   global expr
   expr="0"
   set_display("0")

def press_square():
   pass

def press_perc():
   global expr
   if expr and not expr.endswith("1"):
      expr+= "%"
      set_display(expr)

def current_number():
   last_idx=-1
   for op in "+-*/":
      i =expr.find(op)
      if i> last_idx:
         last_idx=i
   return expr[last_idx +1:]


def press_dot():
   global expr
   cur=current_number()
   if "." in cur:
      return None
   expr +='.'
   set_display(expr)


window = tk.Tk()
window.title("iPhone Style Calculator")
window.configure(bg="#000000")
window.geometry("900x520")

display = tk.Label(window, text="0", anchor="e" , justify="right", 
                   bg="#000000",fg="#FFFFFF",font=("Arial",50),padx=16,pady=28)
display.pack(fill="both") #set settings

frame= tk.Frame(window,bg="#000000",padx=8,pady=8)
frame.pack(fill="both",expand=True)

#row & column
for r in range(5):
    frame.rowconfigure(r,weight=1)
for c in range(4):
    frame.columnconfigure(c,weight=1)

#....button color...
COL_FUNC ="#A5A5A5" #function keys
COL_OP ="#F9F90A" #operators
COL_NUM="#333333" #normal digit
COL_MM2="#1C1C1C" #zero bg
BLACK="#000000"
WHITE="#FFFFFF" 




#..........Row 0 : AC ....
tk.Button(frame, text="AC", command=press_clear,
          bg=COL_FUNC, fg=BLACK, font=("Arial", 20, "bold"), bd=0, relief="flat"
          ).grid(row=0, column=0, sticky="nsew", padx=6, pady=6)

tk.Button(frame, text="√", command=press_square,
          bg=COL_FUNC, fg=BLACK, font=("Arial", 20, "bold"), bd=0, relief="flat"
          ).grid(row=0, column=1, sticky="nsew", padx=6, pady=6)

tk.Button(frame, text="%", command=press_perc,
          bg=COL_FUNC, fg=BLACK, font=("Arial", 20, "bold"), bd=0, relief="flat"
          ).grid(row=0, column=2, sticky="nsew", padx=6, pady=6)

tk.Button(frame, text="÷", command=lambda: pressop("÷"),
          bg=COL_OP,  font=("Arial", 20, "bold"), bd=0, relief="flat"
          ).grid(row=0, column=3, sticky="nsew", padx=6, pady=6)

#........Row 1: 7 8 9 +.....
tk.Button(frame, text="7", command=lambda: pressnum("7"), 
          font=("Arial", 20, "bold")).grid(row=1, column=0, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="8", command=lambda: pressnum("8"), 
          font=("Arial", 20, "bold")).grid(row=1, column=1, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="9", command=lambda: pressnum("9"), 
          font=("Arial", 20, "bold")).grid(row=1, column=2, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="x", command=lambda: pressop("x"),  bg=COL_OP,
          font=("Arial", 20, "bold")).grid(row=1, column=3, sticky="nsew", padx=6, pady=6  )

#.......Row 2: 4 5 6 - .........
tk.Button(frame, text="4", command=lambda: pressnum("4"), 
          font=("Arial", 20, "bold")).grid(row=2, column=0, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="5", command=lambda: pressnum("5"), 
          font=("Arial", 20, "bold")).grid(row=2, column=1, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="6", command=lambda: pressnum("6"), 
          font=("Arial", 20, "bold")).grid(row=2, column=2, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="-", command=lambda: pressop("-"), bg=COL_OP,
          font=("Arial", 20, "bold")).grid(row=2, column=3, sticky="nsew", padx=6, pady=6)

 #------------------ Row 3: 1 2 3 + ------------------
tk.Button(frame, text="1", command=lambda: pressnum("1"), 
          font=("Arial", 20, "bold")).grid(row=3, column=0, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="2", command=lambda: pressnum("5"), 
          font=("Arial", 20, "bold")).grid(row=3, column=1, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="3", command=lambda: pressnum("3"),
          font=("Arial", 20, "bold")).grid(row=3, column=2, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="+", command=lambda: pressop("+"), bg=COL_OP,
          font=("Arial", 20, "bold")).grid(row=3, column=3, sticky="nsew", padx=6, pady=6)




# ------------------ Row 4: 0 . = ------------------
tk.Button(frame, text="0", command=lambda: pressnum("0"),
          bg=COL_MM2, fg=WHITE, font=("Arial", 20, "bold"), bd=0, relief="flat"
          ).grid(row=4, column=0, columnspan=2, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text=".", command=press_dot,
          bg=COL_NUM, fg=WHITE, font=("Arial", 20, "bold"), bd=0, relief="flat"
          ).grid(row=4, column=2, sticky="nsew", padx=6, pady=6)
tk.Button(frame, text="=", command=equal, bg=COL_OP,
          font=("Arial", 20, "bold")).grid(row=4, column=3, sticky="nsew", padx=6, pady=6)

window.mainloop()



