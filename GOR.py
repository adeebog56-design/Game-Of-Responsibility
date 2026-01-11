import tkinter as tk 
import json
import random 
                     
                    
nature_tasks = [   
    "Water any indoor plant lightly",
    "Wipe dust off a plant’s leaves",                                                                                                                                                           
    "Reuse an old jar as a mini pot",
    "Keep one plant near sunlight",
    "Collect dry leaves inside your \nhouse and throw properly",
    "Organize leftoveryour plant area",
    "Use  water from your bottle for plants",
    "Turn off unnecessary lights right now",
    "Turn off unused switches",
    "Reuse scrap paper as notes",
    "Fold old shopping bags neatly for reuse",
    "Place a cloth bag in your school/office bag",
    "Refill a reusable water bottle",
    "Clean your study table to reduce clutter",
    "Keep books/notebooks in one place",
    "Reuse an old cardboard box for storage",
    "Clean dust from a window corner",
    "Replace tissue use with a cloth",
    "Use both sides of paper for rough work",
    "Unplug unused chargers",
    "Delete junk files from your device",
    "Stack old notebooks to reuse blank pages",
    "Clean and store plastic bottles for reuse",
    "Organize your recycling items",
    "Put an indoor plant in a better place",
    "Use a mug while brushing instead \nof running water",
    "Collect all waste paper from your room",
    "Put your pens/pencils in one holder",
    "Reuse an old towel as cleaning cloth",
    "Keep your room ventilated by opening windows",
    "Segregate paper, plastic, and metal waste",
    "Clean your fan or any dusty surface",
    "Fix a loose book/page instead of throwing",
    "Reuse old greeting cards as bookmarks",
    "Save a leaf or flower in a journal",
    "Keep a bowl with water for\nbirds (if balcony available)",
    "Reuse leftover craft materials",
    "Clean and store empty boxes for later use",
    "Make a small plant label from waste cardboard",
    "Reduce screen brightness to save energy",
    "Turn off PC/monitor when not in use",
    "Put away clothes properly instead of leaving around",
    "Use a metal or glass bottle instead of plastic",
    "Reuse packaging material creatively",
    "Arrange stones/shells neatly if you have any",
    "Clean your shoe area to reduce dust",
    "Keep one charging spot instead of many",
    "Reuse old envelopes",
    "Put reusable spoons/cutlery in your bag",
    "Wipe windows using cloth instead of tissues"
]   
    
pollution_tasks = [
    "Use a reusable bottle instead of plastic",
    "Keep a cloth bag ready for future use",
    "Collect all plastic today \ninstead of throwing",
    "Use a cup while brushing to save water",
    "Reduce screen brightness to save energy",
    "Turn off unnecessary lights", 
    "Unplug devices not in use",                                                   
    "Reuse old paper for drafts",
    "Segregate waste into simple categories",
    "Store old batteries separately",
    "Use old containers for storage",
    "Fix torn cloth instead of throwing",
    "Collect wrappers in one bag",
    "Clean dust from electronics",
    "Keep room ventilated",                                                       
    "Reuse old cardboard box",
    "Turn off fans when leaving room",
    "Refill a reusable bottle",
    "Clean and reuse old jars",
    "Keep plastic bottles separately",
    "Use cloth instead of disposable wipes",
    "Store metal waste separately",
    "Use digital notes rather than printing",
    "Close taps properly",
    "Reuse cloth instead of tissue",
    "Delete junk files to reduce \ndigital waste",
    "Use natural light for some time",
    "Keep dustbin closed",
    "Wipe dust from windows or fans",
    "Reuse old bags as storage",
    "Use a bucket/mug instead of \nrunning tap",
    "Store recyclable materials",
    "Reuse newspapers for packing",
    "Store leftover food properly",     
    "Donate old clothes instead of throwing",
    "Use refill pens instead of new ones",
    "Reuse sweet/chips containers",           
    "Keep room dust-free",
    "Keep a small indoor plant near study table",
    "Avoid disposable plates/cups",
    "Turn off WiFi/Bluetooth if not needed",
    "Throw waste in the right bin \noutside",
    "Reuse one old object today",
    "Store glass items safely",
    "Use old box to store cables",
    "Clean laptop or PC vents",
    "Avoid loud noise pollution",
    "Fold plastic bags neatly",
    "Keep all recyclable items together"
]

civic_tasks = [
    "Say thank you to someone today",
    "Clean your room for 2 minutes",
    "Speak politely for the next hour",
    "Stand up straight and improve posture",
    "Keep your shoes aligned properly",
    "Put dishes in the sink after eating",
    "Don’t interrupt people while \nthey speak",
    "Read something for 5 minutes",
    "Arrange your school/office bag neatly",
    "Throw all waste into a dustbin",
    "Fold your blanket properly",
    "Wash your water bottle",
    "Clean your phone screen or \nspectacles",
    "Organize your clothes",
    "Wipe your study table",
    "Say sorry sincerely once",
    "Brush your teeth without \nwasting water",
    "Keep shoes and socks in the right place",
    "Talk calmly even if annoyed",
    "Avoid shouting for 1 hour",
    "Help someone at home with a small task",
    "Close doors gently, not loudly",
    "Place your bag down gently",
    "Arrange books neatly",
    "Keep headphones/wires tangle-free",
    "Maintain hygiene—wash hands properly",
    "Sit properly while eating",
    "Give someone a genuine compliment",
    "Reduce screen time for 10 minutes",
    "Drink water mindfully",
    "Keep desk neat and minimalistic",
    "Avoid negative talk/gossip",
    "Keep your wallet tidy",
    "Keep your shoes clean",
    "Put things back where they belong",
    "Speak respectfully to everyone",
    "Practice deep breathing for 20 seconds",
    "Take responsibility for one small mistake",
    "Say 'please' when asking something",
    "Close taps tightly",
    "Listen properly to elders",
    "Clean your keyboard and mouse",
    "Avoid slamming drawers or doors",
    "Walk without dragging feet",
    "Share something small with someone",
    "Keep your phone volume low",
    "Avoid complaining for 1 hour",
    "Keep your surroundings peaceful"
]


# second lets make json systems and point system 
# first make variables                            

root = tk.Tk()
root.title("GoR ( Game of Responsibility )")                  
root.geometry("800x700")


home_frame = tk.Frame(root, bg="#F5F0E6")
pl = tk.Frame(root, bg="#1E1E1E")
nat = tk.Frame(root, bg="#E8F3E8")
cvl = tk.Frame(root, bg="#EDE7F6")
First_Occur = tk.Frame(root,bg="#F5F0E6")
ach = tk.Frame(root,bg='#F5F0E6')
def hide_all_frames():
    home_frame.pack_forget()
    pl.pack_forget()
    cvl.pack_forget()
    nat.pack_forget()
    First_Occur.pack_forget()
    ach.pack_forget()

def show_frame(frame):
    hide_all_frames()
    frame.pack(fill="both", expand=True)
             
             
             
tk.Label(First_Occur,text='Welcome to Project anonymous',bg='#F5F0E6',fg='#3A3A3A',font=("Segoe UI", 22, "bold")).pack(pady=10)
name=tk.Entry(First_Occur,text = "Name: ",fg='#333333',bg='#FFFFFF',font=("Segoe UI", 12))
tk.Button(First_Occur,text='Lets Start -->',fg='#333333',bg='#DED7C6',font=("Segoe UI", 20), command=lambda: save_name()).pack(pady=30)
name.pack(pady=20)

tk.Button(ach, text="<--",width=20,fg='#FFFFFF',bg='#2D6A4F', font=("Segoe UI", 12),command=lambda: show_frame(home_frame)).pack(pady=10)
tk.Label(ach,text='🌿 Eco-Hero Achievements 🌍',bg='#F5F0E6',fg='#3B2F2F',font=("Segoe UI", 18, "bold")).pack(pady=5)
achievements_data = [
    {"name":"🌱 Nature Beginner - Complete 10 Nature Tasks", "type":"nat", "count":10},
    {"name":"🌿 Nature Master - Complete 25 Nature Tasks", "type":"nat", "count":25},
    {"name":"🌳 Eco Guardian - Complete 50 Nature Tasks", "type":"nat", "count":50},
    {"name":"🚮 Pollution Controller - Complete 10 Pollution-Control Tasks", "type":"pal", "count":10},
    {"name":"🌏 Pollution Warrior - Complete 25 Pollution-Control Tasks", "type":"pal", "count":25},
    {"name":"🛑 Pollution Eliminator - Complete 50 Pollution-Control Tasks", "type":"pal", "count":50},
    {"name":"🧹 Civic Sense Beginner - Complete 10 Civic-Sense Tasks", "type":"civic", "count":10},
    {"name":"🏛 Civic Sense Master - Complete 25 Civic-Sense Tasks", "type":"civic", "count":25},
    {"name":"👑 Civilized Hero - Complete 50 Civic-Sense Tasks", "type":"civic", "count":50},
    {"name":"🏆 Ultimate Eco-Citizen - Complete 100 Tasks Overall", "type":"total", "count":100}
]

def show_achievements():
    for widget in ach.winfo_children():
        if isinstance(widget, tk.Frame):
            widget.destroy()
    for a in achievements_data:
        row = tk.Frame(ach, bg="#F5F0E6")
        row.pack(fill="x", padx=20, pady=5)

        lbl = tk.Label(row, text=a["name"], font=("Segoe UI", 12), bg="#FFF9EE", fg="#333")
        lbl.pack(side="left", padx=10, pady=5)

        if a["type"] == "total":
            completed = info.get('nat', 0) + info.get('pal', 0) + info.get('civic', 0)
        else:
            completed = info.get(a["type"], 0)

        if completed >= a["count"]:
            status_text = "Done"
            status_fg = "#28A745"
        else:
            status_text = "Incomplete"
            status_fg = "#DC3545"

        btn = tk.Button(row, text=status_text, fg = status_fg , bg="#FFF9EE", font=("Segoe UI", 12, "bold"), width=12)
        btn.pack(side="right", padx=10)                  
        btn.config(state="disabled")


def save_name():
    info['name'] = name.get().strip().capitalize()
    with open("Record.json", "w") as f:
        json.dump(info, f)
    show_frame(home_frame)

try:
    with open("Record.json") as file:
        info = json.load(file)
    show_frame(home_frame)
except:
    show_frame(First_Occur)
    info = {'name': "", 'points': 0, 'lvl': 0,
            'nat':0,'pal':0,'civic':0}

points_var = tk.StringVar(value=f"Points : {info['points']}")
level_var = tk.StringVar(value=f"Your Level : {info['lvl']}")


def refresh_nature():
    global t1
    t1.config(text=random.choice(nature_tasks))
    t1.pack(pady=20)

def refresh_pollution():
    global t2       
    t2.config(text=random.choice(pollution_tasks))
    t2.pack(pady=20)
    
def refresh_civilised():
    global t3  
    t3.config(text=random.choice(civic_tasks))
    t3.pack(pady=20)

def refresh_nature2():
    global t1
    t1.config(text=random.choice(nature_tasks))
    t1.pack(pady=20)
    info['points'] += 1
    info['nat'] +=1
    with open('Record.json','w') as file:
            json.dump(info,file)
    points_var.set(f"Points : {info['points']}")
    level_var.set(f"Your Level : {info['lvl']}")
    if info['lvl'] <20 and info['points'] >=10:
         info['lvl']+=1
         info['points'] = 0
         with open('Record.json','w') as file:
                    json.dump(info,file)

    if info['lvl'] >=20 and info['points'] >=50:
         info['lvl'] += 1
         info['points']=0
         with open('Record.json','w') as file:
                    json.dump(info,file)  

def refresh_pollution2():
    global t2
    t2.config(text=random.choice(pollution_tasks))
    t2.pack(pady=20)
    info['points'] += 3
    info['pal'] +=1
    with open('Record.json','w') as file:
            json.dump(info,file)
    points_var.set(f"Points : {info['points']}")
    level_var.set(f"Your Level : {info['lvl']}")
    if info['lvl'] <20 and info['points'] >=10:
         info['lvl']+=1
         info['points'] = 0
         with open('Record.json','w') as file:
                    json.dump(info,file)

    if info['lvl'] >=20 and info['points'] >=50:
         info['lvl'] += 1
         info['points']=0
         with open('Record.json','w') as file:
                    json.dump(info,file)  

def refresh_civilised2():
    global t3
    t3.config(text=random.choice(civic_tasks))
    t3.pack(pady=20)
    info['points'] += 2
    info['civic'] +=1
    with open('Record.json','w') as file:                                                                                                                                                                                                          
            json.dump(info,file)
    points_var.set(f"Points : {info['points']}")
    level_var.set(f"Your Level : {info['lvl']}")

    if info['lvl'] <20 and info['points'] >=10:
         info['lvl']+=1
         info['points'] = 0
         with open('Record.json','w') as file:
                    json.dump(info,file)

    if info['lvl'] >=20 and info['points'] >=50:
         info['lvl'] += 1
         info['points']=0
         with open('Record.json','w') as file:
                    json.dump(info,file)  


tk.Button(home_frame, text="ACH", fg='#333333', bg='#C2A77A', width=15, font=("Segoe UI", 15),
command=lambda:[show_achievements(), show_frame(ach)]).pack(pady=15)


tk.Label(home_frame, textvariable=points_var, fg='#3A3A3A', bg='#F5F0E6', font=("Segoe UI", 20, "bold")).pack(pady=5)
tk.Label(home_frame, textvariable=level_var, fg='#3A3A3A', bg='#F5F0E6', font=("Segoe UI", 20, "bold")).pack(pady=5)
tk.Label(home_frame, text="Home Window",fg='#3A3A3A',bg='#F5F0E6' ,font=("Segoe UI", 30, "bold")).pack(pady=20)
tk.Button(home_frame, text="Save Earth",fg='#333333',bg='#C2A77A', width=30,font=("Segoe UI", 20) ,command=lambda: (show_frame(nat))).pack(pady=10)
tk.Button(home_frame, text="Controle Pollution",fg='#333333',bg='#BFA17E',width=30, font=("Segoe UI", 20) ,command=lambda:( show_frame(pl))).pack(pady=10)
tk.Button(home_frame, text="Be Civilised ",fg='#333333',bg='#C2A77A', width=30,font=("Segoe UI", 20) ,command=lambda:( show_frame(cvl))).pack(pady=10)

tk.Button(nat, text="<--",width=20,fg='#FFFFFF',bg='#2D6A4F', font=("Segoe UI", 12),command=lambda: show_frame(home_frame)).pack(pady=10)
t1=tk.Label(nat, text=random.choice(nature_tasks),fg='#1B4332',bg='#E8F3E8' ,font= ("Segoe UI", 22, "bold"))
t1.pack(pady=20)
tk.Button(nat, text="Done",fg='#000000',bg='#28A745',width=20, font=("Segoe UI", 25),command=refresh_nature2).pack(pady=5)
tk.Button(nat, text="Not Done",fg='#000000',bg='#DC3545',width=20, font=("Segoe UI", 25),command=refresh_nature).pack(pady=5)


tk.Button(pl, text="<--",width=20,fg='#FFFFFF',bg='#3C3C3C', font=("JetBrains Mono", 8),command=lambda: show_frame(home_frame)).pack(pady=10)
t2=tk.Label(pl, text=random.choice(pollution_tasks),fg='#D4D4D4' ,bg='#1E1E1E',font=("JetBrains Mono", 20, "bold"))
t2.pack(pady=20)
tk.Button(pl, text="Done",fg='#000000',bg='#28A745',width=20, font=("JetBrains Mono", 25),command=refresh_pollution2).pack(pady=5)
tk.Button(pl, text="Not Done",fg='#000000',bg='#DC3545',width=20, font=("JetBrains Mono",25),command=refresh_pollution).pack(pady=5)


tk.Button(cvl, text="<--",fg='#4A3A6B',width=20,bg='#D1C4E9', font=("Poppins", 8),command=lambda: show_frame(home_frame)).pack(pady=10)
t3=tk.Label(cvl, text=random.choice(civic_tasks),fg='#5E4B8B',bg='#EDE7F6', font= ("Poppins", 22, "bold"))
t3.pack(pady=20)
tk.Button(cvl, text="Done",fg='#000000',bg='#28A745',width=20, font=("Poppins", 25),command=refresh_civilised2).pack(pady=5)
tk.Button(cvl, text="Not Done",fg='#000000',bg='#DC3545',width=20, font=("Poppins", 25),command=refresh_civilised).pack(pady=5)


root.mainloop()

