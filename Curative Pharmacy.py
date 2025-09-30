from tkinter import *
from PIL import ImageTk,Image
import sqlite3


root=Tk()
root.title('Curative Pharmacy')
root.geometry("680x550")
root.iconbitmap("Users/shloksaraf/Desktop/Project/icon1.ico")
root.configure(bg='#D9D7F1')
#-----------------------------------------------------------------------------------------------------
'''
conn=sqlite3.connect('medicine.db')

c=conn.cursor()

c.execute("""CREATE TABLE medicine1(
        name text,
        quantity integer,
        price integer,
        amount integer
        )""")
  
            
conn.commit()

conn.close()
'''
global shop
global inf1
global inf2
global main_list
global constipation
global headache
global diabetes
global thyroid
global acidity
global sinusitis
global rashes
global cough_cold
global fever
#---------------------
global main_list
#functions
def bill():
    global shop
    shop.destroy()
    global sho
    sho=Tk()
    sho.title('Curative Pharmacy')
    
    sho.configure(bg='#98BAE7')
    sho.iconbitmap("Users/shloksaraf/Desktop/Project/icon1.ico")
    conn=sqlite3.connect('medicine.db')

    c=conn.cursor()
    c.execute("SELECT * FROM medicine1")
    rec=c.fetchall()
    n=1
    inf2=Label(sho,text='Bill',font=("Agency FB",25,"bold"),fg='blue',bg='#98BAE7')
    inf2.grid(row=0,column=0,columnspan=5,sticky=W+E,padx=5,pady=5)
    o=0
    while n<(len(rec)+1):
        x=rec[n-1]
        inf2=Label(sho,text=str(n),font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
        inf2.grid(row=n,column=0,padx=10,pady=10)
        inf2=Label(sho,text=x[0],font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
        inf2.grid(row=n,column=1,padx=10,pady=10)
        inf2=Label(sho,text=x[1],font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
        inf2.grid(row=n,column=2,padx=10,pady=10)
        inf2=Label(sho,text=x[2],font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
        inf2.grid(row=n,column=3,padx=10,pady=10)
        inf2=Label(sho,text=x[3],font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
        inf2.grid(row=n,column=4,padx=10,pady=10)
        n+=1
        o+=int(x[3])
    inf2=Label(sho,text='----------------------------------------------------',font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf2.grid(row=n,column=0,columnspan=5,sticky=W+E,padx=5,pady=5)
    inf2=Label(sho,text='Total:',font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf2.grid(row=n+1,column=3,padx=5,pady=5)
    inf2=Label(sho,text=o,font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf2.grid(row=n+1,column=4,padx=5,pady=5)
    ex=Button(sho,text="Exit",font=("Agency FB",10,"bold"),fg='#143F6B',command=delet)
    ex.grid(row=n+2,column=0,columnspan=5,pady=10,sticky=W+E,padx=10)
    n=0
    conn.commit()
    conn.close()
def delet():
    sho.destroy()
    conn=sqlite3.connect('medicine.db')

    c=conn.cursor()

    c.execute("DELETE from medicine1")
    conn.commit()
    conn.close()
    
def submit4 (m,p):
    q=qty_entry.get()
    a=int(q)*p
    conn=sqlite3.connect('medicine.db')

    c=conn.cursor()
    c.execute('INSERT INTO medicine1 VALUES (:name,:quantity,:price,:amount)',
                {
                    'name':m,
                    'quantity':q,
                    'price':p,
                    'amount':a
                })
    conn.commit()

    conn.close()
    
    qty_entry.delete(0,END)
    
    
    inf2=Label(shop,text="*To purchase more item press next or press bill:",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf2.grid(row=5,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    submite=Button(shop,text="Next",font=("Agency FB",10,"bold"),fg='#143F6B',command=submit5)
    submite.grid(row=6,column=0,pady=10,sticky=W+E,padx=(10,0))
    submite=Button(shop,text="Bill",font=("Agency FB",10,"bold"),fg='#143F6B',command=bill)
    submite.grid(row=6,column=1,pady=10,sticky=W+E,padx=(10,0))
def qty(med,price):
    global qty_entry
    global submite
    global qty1
    qty1=Label(shop,text="Quantity:",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    qty1.grid(row=3,column=0,sticky=W,padx=10)
    submite=Button(shop,text="Submit",font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda:submit4(med,price))
    submite.grid(row=4,column=0,columnspan=2,pady=10,sticky=W+E,padx=(10,0))
    
    qty_entry=Entry(shop,width=30,borderwidth=5,relief="ridge")
    qty_entry.grid(row=3,column=1,pady=(10,0),ipadx=10,sticky=W+E)
def login1 ():
    global log1
    log1=Tk()
    log1.title('Curative Pharmacy')
    log1.geometry("650x270")
    log1.configure(bg='#FFD59E')
    log1.iconbitmap("Users/shloksaraf/Desktop/Project/icon1.ico")
#--------------------------------------------------------
    
    inform=Label(log1,text="*Enter the following details.",font=("Agency FB",15,"bold"),fg='blue',bg='#FFD59E')
    inform.grid(row=0,column=0,sticky=W,padx=10,pady=10)
#--------------------------------------------------------------
    global username_entry2
    global password_entry2
    username2=Label(log1,text="Username:",font=("Agency FB",15,"bold"),fg='#066163',bg='#FFD59E')
    username2.grid(row=1,column=0,sticky=W,padx=10)

    password2=Label(log1,text="Password",font=("Agency FB",15,"bold"),fg='#066163',bg='#FFD59E')
    password2.grid(row=2,column=0,sticky=W,padx=10)
#----------------------------------------------------------------
    username_entry2=Entry(log1,width=30,borderwidth=5,relief="ridge")
    username_entry2.grid(row=1,column=1,padx=(20,0),pady=(10,0),ipadx=50,sticky=E)
    
    password_entry2=Entry(log1,show='*',width=30,borderwidth=5,relief="ridge")
    password_entry2.grid(row=2,column=1,padx=(20,0),pady=(10,0),ipadx=50,sticky=E)
#-------------------------------------------------------------------

    submit2=Button(log1,text="Submit",font=("Agency FB",10,"bold"),fg='#143F6B',command=submit3)
    submit2.grid(row=3,column=0,columnspan=2,pady=10,sticky=W+E,padx=(10,0))
    inform=Label(log1,text="",font=("Agency FB",10,"bold"),fg='#193498',bg='#FFD59E')
    inform.grid(row=4,column=0,sticky=W+E,columnspan=2,padx=10,pady=(0,10))
    inform=Label(log1,text="Always to help you.",font=("Adine Kirnberg",25,"bold"),fg='#193498',bg='#FFD59E')
    inform.grid(row=5,column=0,sticky=W+E,columnspan=3,padx=10,pady=10)
    log1.mainloop()

def submit5():
    global shop
    shop.destroy()
    conn=sqlite3.connect('user.db')

    c=conn.cursor()
    
    
    shop=Tk()
    shop.title('Curative Pharmacy')
    shop.geometry("700x600")
    shop.configure(bg='#98BAE7')
    shop.iconbitmap("/Users/shloksaraf/Desktop/Project/icon1.ico")
                
    global inf1
    global inf2
    global main_list
    global constipation
    global headache
    global diabetes
    global thyroid
    global acidity
    global sinusitis
    global rashes
    global cough_cold
    global fever
                
                #General Info
    inf1=Label(shop,text="*From here you can purchase medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf1.grid(row=0,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    inf2=Label(shop,text="*Select the problem from which you are suffering:",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf2.grid(row=1,column=0,sticky=W,padx=10,pady=10)

                #Create Buttons of the Diseases
    fever=Button(shop,text="Fever",font=("Agency FB",10,"bold"),fg='#143F6B',command=fever1)
    fever.grid(row=2,column=0,pady=10,sticky=W+E,padx=(10,0))
    cough_cold=Button(shop,text="Cough and Cold",font=("Agency FB",10,"bold"),fg='#143F6B',command=coughcold)
    cough_cold.grid(row=3,column=0,pady=(0,10),sticky=W+E,padx=(10,0))
    constipation=Button(shop,text="Constipation",font=("Agency FB",10,"bold"),fg='#143F6B',command=constip)
    constipation.grid(row=4,column=0,pady=10,sticky=W+E,padx=(10,0))
    headache=Button(shop,text="Headache",font=("Agency FB",10,"bold"),fg='#143F6B',command=head)
    headache.grid(row=5,column=0,pady=10,sticky=W+E,padx=(10,0))
    diabetes=Button(shop,text="Diabetes",font=("Agency FB",10,"bold"),fg='#143F6B',command=diabetypes)
    diabetes.grid(row=6,column=0,pady=10,sticky=W+E,padx=(10,0))
                
    thyroid=Button(shop,text="Thyroid",font=("Agency FB",10,"bold"),fg='#143F6B',command=thyro)
    thyroid.grid(row=7,column=0,pady=10,sticky=W+E,padx=(10,0))
    acidity=Button(shop,text="Acidity",font=("Agency FB",10,"bold"),fg='#143F6B',command=acidt)
    acidity.grid(row=8,column=0,pady=10,sticky=W+E,padx=(10,0))
                
    sinusitis=Button(shop,text="Sinusitis",font=("Agency FB",10,"bold"),fg='#143F6B',command=sinus)
    sinusitis.grid(row=9,column=0,pady=10,sticky=W+E,padx=(10,0))
    rashes=Button(shop,text="Rashes",font=("Agency FB",10,"bold"),fg='#143F6B',command=rash)
    rashes.grid(row=10,column=0,pady=10,sticky=W+E,padx=(10,0))
    exit2=Button(shop,text="Exit",font=("Agency FB",10,"bold"),fg='#143F6B',command=dele)
    exit2.grid(row=11,column=0,pady=10,sticky=W+E,padx=(10,0))
    main_list=[inf2, cough_cold, fever, constipation, headache, diabetes, thyroid, acidity, sinusitis, rashes]
    shop.mainloop()
def dele():
    
    shop.destroy()
    conn=sqlite3.connect('medicine.db')

    c=conn.cursor()

    c.execute("DELETE from medicine1")
    conn.commit()
    conn.close()
    
def submit3():
    use=username_entry2.get()
    pass1=password_entry2.get()
    y=0
    x=0
    conn=sqlite3.connect('user.db')

    c=conn.cursor()
    c.execute("SELECT * FROM user")
    record=c.fetchall()
    while y==0 and x<len(record):
        rec0=record[x]
        if use==rec0[2]:
            if pass1==rec0[6]:
                y=1
                log1.destroy()
                global shop
                shop=Tk()
                shop.title('Curative Pharmacy')
                shop.geometry("700x600")
                shop.configure(bg='#98BAE7')
                shop.iconbitmap("Users/shloksaraf/Desktop/Project/icon1.ico")
                
                global inf1
                global inf2
                global main_list
                global constipation
                global headache
                global diabetes
                global thyroid
                global acidity
                global sinusitis
                global rashes
                global cough_cold
                global fever
                
                
                
                
                #General Info
                inf1=Label(shop,text="*From here you can purchase medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
                inf1.grid(row=0,column=0,columnspan=2,sticky=W,padx=10,pady=10)
                inf2=Label(shop,text="*Select the problem from which you are suffering:",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
                inf2.grid(row=1,column=0,sticky=W,padx=10,pady=10)

                #Create Buttons of the Diseases
                fever=Button(shop,text="Fever",font=("Agency FB",10,"bold"),fg='#143F6B',command=fever1)
                fever.grid(row=2,column=0,pady=10,sticky=W+E,padx=(10,0))
                cough_cold=Button(shop,text="Cough and Cold",font=("Agency FB",10,"bold"),fg='#143F6B',command=coughcold)
                cough_cold.grid(row=3,column=0,pady=(0,10),sticky=W+E,padx=(10,0))
                constipation=Button(shop,text="Constipation",font=("Agency FB",10,"bold"),fg='#143F6B',command=constip)
                constipation.grid(row=4,column=0,pady=10,sticky=W+E,padx=(10,0))
                headache=Button(shop,text="Headache",font=("Agency FB",10,"bold"),fg='#143F6B',command=head)
                headache.grid(row=5,column=0,pady=10,sticky=W+E,padx=(10,0))
                diabetes=Button(shop,text="Diabetes",font=("Agency FB",10,"bold"),fg='#143F6B',command=diabetypes)
                diabetes.grid(row=6,column=0,pady=10,sticky=W+E,padx=(10,0))
                
                thyroid=Button(shop,text="Thyroid",font=("Agency FB",10,"bold"),fg='#143F6B',command=thyro)
                thyroid.grid(row=7,column=0,pady=10,sticky=W+E,padx=(10,0))
                acidity=Button(shop,text="Acidity",font=("Agency FB",10,"bold"),fg='#143F6B',command=acidt)
                acidity.grid(row=8,column=0,pady=10,sticky=W+E,padx=(10,0))
                
                sinusitis=Button(shop,text="Sinusitis",font=("Agency FB",10,"bold"),fg='#143F6B',command=sinus)
                sinusitis.grid(row=9,column=0,pady=10,sticky=W+E,padx=(10,0))
                rashes=Button(shop,text="Rashes",font=("Agency FB",10,"bold"),fg='#143F6B',command=rash)
                rashes.grid(row=10,column=0,pady=10,sticky=W+E,padx=(10,0))
                exit2=Button(shop,text="Exit",font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: shop.destroy())
                exit2.grid(row=11,column=0,pady=10,sticky=W+E,padx=(10,0))
                global main_list
                main_list=[inf2, cough_cold, fever, constipation, headache, diabetes, thyroid, acidity, sinusitis, rashes]
                shop.mainloop()
            else:
                x+=1
                y=0
        else:
            x+=1
            y=0

    if y==0:
        inform=Label(log1,text="Username or password is incorrect",font=("Agency FB",10,"bold"),fg='#193498',bg='#FFD59E')
        inform.grid(row=4,column=0,sticky=W+E,columnspan=2,padx=10,pady=(0,10))
    else:
        y=0

def coughcold():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Maxtra Cough Syrup"
    type2 = "Dominic-500mg"
    price1 = 100
    price2 = 20
    
    #Notices
    global inf3
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    global med1
    global med2
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
def head():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Paracetamol"
    type2 = "Dolo"
    price1 = 30
    price2 = 20
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
def constip():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Lenzol-10mg"
    type2 = "Pruease-2mg"
    price1 = 30
    price2 = 20
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
def fever1():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Cifakind Tablets"
    type2 = "CalPol-500mg"
    price1 = 30
    price2 = 130
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
def diabetypes():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Diabetes Type-1 Moxica 250mg"
    type2 = "Diabetes Type-2 Moxica 500mg"
    price1 = 500
    price2 = 300
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))

def thyro():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Thyronorm-25mg"
    type2 = "Thyrox-50mg"
    price1 = 100
    price2 = 120
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))

def acidt():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Pudinhara"
    type2 = "LSR-10mg"
    price1 = 80
    price2 = 110
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))

def sinus():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Agethrol"
    type2 = "Montelukast"
    price1 = 200
    price2 = 220
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
def rash():
    for x in main_list:
        x.destroy()
        
    #Define Meds and their prices
    type1 = "Cotaryl Cream"
    type2 = "Flucid Cream"
    price1 = 130
    price2 = 140
    
    #Notices
    inf3=Label(shop,text="*Choose the medicine.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inf3.grid(row=1,column=0,columnspan=2,sticky=W,padx=10,pady=10)
    
    #Create Med Buttons
    med1=Button(shop,text=type1,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type1,price1))
    med1.grid(row=2,column=0,pady=10,ipadx=70,sticky=W+E,padx=(10,0))
    
    med2=Button(shop,text=type2,font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: qty(type2,price2))
    med2.grid(row=2,column=1,pady=10,ipadx=70,sticky=W+E,padx=(10,0))





def submit1():
    user=username_entry.get()
    y=0
    x=0
    conn=sqlite3.connect('user.db')

    c=conn.cursor()
    c.execute("SELECT * FROM user")
    record=c.fetchall()
    while y==0 and x<len(record):
        rec0=record[x]
        
        if user!=rec0[2]:
            y=0
            
            x+=1
                
        else:
            inform=Label(reg1,text="Username already exists",font=("Agency FB",10,"bold"),fg='#193498',bg='#98BAE7')
            inform.grid(row=9,column=0,sticky=W+E,columnspan=2,padx=10,pady=(0,10))
            x=0
            y=1
            
        
    if y==0:                        
        c.execute('INSERT INTO user VALUES (:name,:surname,:username,:email,:address,:phone_no,:password)',
                {
                    'name':name_entry.get(),
                    'surname':surname_entry.get(),
                    'username':username_entry.get(),
                    'email':email_entry.get(),
                    'address':address_entry.get(),
                    'phone_no':phone_no_entry.get(),
                    'password':password_entry.get(),
                })
        name_entry.delete(0,END)
        surname_entry.delete(0,END)
        username_entry.delete(0,END)
        email_entry.delete(0,END)
        address_entry.delete(0,END)
        phone_no_entry.delete(0,END)
        password_entry.delete(0,END)
        inform=Label(reg1,text="Registered successfully",font=("Agency FB",10,"bold"),fg='#193498',bg='#98BAE7')
        inform.grid(row=9,column=0,sticky=W+E,columnspan=2,padx=10,pady=(0,10))
    else:
        y=0
    conn.commit()

    conn.close()
    
    
'''
conn=sqlite3.connect('user.db')

c=conn.cursor()

c.execute("""CREATE TABLE user(
        name text,
        surname text,
        username text,
        email text,
        address text,
        phone_no text,
        password text
        )""")
  
            
conn.commit()

conn.close()
'''    
def register1 ():
    global reg1
    reg1=Tk()
    reg1.title('Curative Pharmacy')
    reg1.geometry("850x500")
    reg1.configure(bg='#98BAE7')
    reg1.iconbitmap("Users/shloksaraf/Desktop/Project/icon1.ico")
    inform=Label(reg1,text="*Fill the following details.",font=("Agency FB",15,"bold"),fg='blue',bg='#98BAE7')
    inform.grid(row=0,column=0,sticky=W,padx=10,pady=10)

#-----------

    name1=Label(reg1,text="First Name:",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    name1.grid(row=1,column=0,sticky=W,padx=10)

    surname1=Label(reg1,text="Last Name:",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    surname1.grid(row=2,column=0,sticky=W,padx=10,pady=10)

    username1=Label(reg1,text="Username:",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    username1.grid(row=3,column=0,sticky=W,padx=10)

    email1=Label(reg1,text="Email id:",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    email1.grid(row=4,column=0,sticky=W,padx=10,pady=10)
    
    address1=Label(reg1,text="Complete address:",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    address1.grid(row=5,column=0,sticky=W,padx=10)

    phone_no1=Label(reg1,text="Phone no.:",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    phone_no1.grid(row=6,column=0,sticky=W,padx=10,pady=10)

    password1=Label(reg1,text="Password",font=("Agency FB",15,"bold"),fg='#066163',bg='#98BAE7')
    password1.grid(row=7,column=0,sticky=W,padx=10)

    inform=Label(reg1,text="Always to help you.",font=("Adine Kirnberg",25,"bold"),fg='#193498',bg='#98BAE7')
    inform.grid(row=11,column=0,sticky=W+E,columnspan=2,padx=10,pady=10)

#------------------------------------------------------------------------------------------------------
    global name_entry
    name_entry=Entry(reg1,width=30,borderwidth=5,relief="ridge")
    name_entry.grid(row=1,column=1,padx=(20,0),pady=(10,0),ipadx=150,sticky=E)

    global surname_entry
    surname_entry=Entry(reg1,width=30,borderwidth=5,relief="ridge")
    surname_entry.grid(row=2,column=1,padx=(20,0),ipadx=150,sticky=E)

    global username_entry
    username_entry=Entry(reg1,width=30,borderwidth=5,relief="ridge")
    username_entry.grid(row=3,column=1,padx=(20,0),ipadx=150,sticky=E)

    global email_entry
    email_entry=Entry(reg1,width=30,borderwidth=5,relief="ridge")
    email_entry.grid(row=4,column=1,padx=(20,0),ipadx=150,sticky=E)

    global address_entry
    address_entry=Entry(reg1,width=30,borderwidth=5,relief="ridge")
    address_entry.grid(row=5,column=1,padx=(20,0),ipadx=150,sticky=E)

    global phone_no_entry
    phone_no_entry=Entry(reg1,width=30,borderwidth=5,relief="ridge")
    phone_no_entry.grid(row=6,column=1,padx=(20,0),ipadx=150,sticky=E)

    global password_entry
    password_entry=Entry(reg1,show='*',width=30,borderwidth=5,relief="ridge")
    password_entry.grid(row=7,column=1,padx=(20,0),ipadx=150,sticky=E)
    
    submit=Button(reg1,text="Submit",font=("Agency FB",10,"bold"),fg='#143F6B',command=submit1)
    submit.grid(row=8,column=0,columnspan=2,pady=10,sticky=W+E,padx=(10,0))

    inform=Label(reg1,text="",fg='#193498',bg='#98BAE7')
    inform.grid(row=9,column=0,sticky=W+E,columnspan=2,padx=10,pady=(0,10))
    
    exit1=Button(reg1,text="Exit",font=("Agency FB",10,"bold"),fg='#143F6B',command=lambda: reg1.destroy())
    exit1.grid(row=10,column=0,columnspan=2,pady=(0,10),sticky=W+E,padx=(10,0))

    reg1.mainloop()


    
#------------------------------------------------------------------------------------------------------


frame=LabelFrame(root,text='Welcome',font=("Agency FB",20,"bold"),fg='#143F6B',bg='#D9D7F1',borderwidth=10,relief="groove",padx=100,pady=10)
frame.grid(row=1,column=0,padx=10,pady=(0,10),columnspan=3)

#buttons
login=Button(frame,text="Login",font=("Courier New",15,"bold"),fg='#143F6B',command=login1)
login.grid(row=0,column=0,ipadx=140)

Register=Button(frame,text="Register",font=("Courier New",15,"bold"),fg='#143F6B',command=register1)
Register.grid(row=1,column=0,ipadx=124,pady=15)

exit1=Button(frame,text="Exit",font=("Courier New",15,"bold"),fg='#143F6B',command=lambda: root.destroy())
exit1.grid(row=2,column=0,ipadx=148,pady=(0,15))

#------------------------------------------------------------------------------------------------------

#image logo

img1 = ImageTk.PhotoImage(Image.open("/Users/shloksaraf/Desktop/Project/logo.png"))
i=Label(root,image=img1,bg='#D9D7F1')
i.grid(row=0,column=0,pady=20,padx=20,columnspan=3)
#------------------------------------------------------------------------------------------------------

#information

inform=Label(root,text="* Login to buy products.",font=("Courier New",10,"bold"),fg='blue',bg='#D9D7F1')
inform.grid(row=2,column=0,sticky=W,padx=59)
inform=Label(root,text="* Register if you are new costumer.",font=("Courier New",10,"bold"),fg='blue',bg='#D9D7F1')
inform.grid(row=3,column=0,sticky=W,padx=59)
inform=Label(root,text="Always to help you.",font=("Adine Kirnberg",25,"bold"),fg='#193498',bg='#D9D7F1')
inform.grid(row=9,column=0,sticky=W+E,columnspan=3,padx=10,pady=10)

#------------------------------------------------------------------------------------------------------
#Delete

conn=sqlite3.connect('medicine.db')

c=conn.cursor()

c.execute("DELETE from medicine1")
conn.commit()
conn.close()

#show
'''
conn=sqlite3.connect('medicine.db')

c=conn.cursor()

c.execute("SELECT * FROM medicine1")
x=c.fetchall()

m=Label(root,text=x)
m.grid(row=9,column=0,columnspan=3)
    
conn.commit()

conn.close()
'''
root.mainloop()
