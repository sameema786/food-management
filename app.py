from tkinter import *
from PIL import Image, ImageTk
import mysql.connector
from tkinter import messagebox,ttk

class Main:
    def module(self):
        top = Tk()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/pngtree-taobao-vector-cartoon-work-chef-cooking-apple-table-and-chair-poster-image_129030.jpg")
        image=image.resize((1400,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        Label(top, text="MS RESTAURANT MANAGEMENT", font=("italic", 25)).place(x=450, y=55)
        Button(top, text="User Login", command=self.userlogin, font=("italic", 20)).place(x=600, y=230)
        Button(top, text="Admin Login", command=self.adminlogin, font=("italic", 20)).place(x=600, y=400)
        top.mainloop()

    def userlogin(self):
        top = Toplevel()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/pngtree-cartoon-gourmet-food-hamburger-yellow-banner-picture-image_1092229.jpg")
        image=image.resize((1400,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        Label(top, text="USER LOGIN", font=("italic", 25)).place(x=640, y=30)
        Label(top, text="Username:", font=("italic", 20)).place(x=500, y=200)
        self.e1 = Entry(top, width=40)
        self.e1.place(x=750, y=220)
        Label(top, text="Password:", font=("italic", 20)).place(x=500, y=350)
        self.e2 = Entry(top, width=40, show='*')
        self.e2.place(x=750, y=370)
        Button(top, text="Submit", command=self.menu, font=("italic", 20)).place(x=700, y=500)
       

    def adminlogin(self):
        top = Toplevel()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/italian-pasta-border-falling-raw-260nw-2203734725.webp")
        image=image.resize((1400,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        Label(top, text="ADMIN LOGIN", font=("italic", 25)).place(x=680, y=30)
        Label(top, text="Username:", font=("italic", 20)).place(x=500, y=200)
        self.e1 = Entry(top, width=40)
        self.e1.place(x=750, y=220)
        Label(top, text="Password:", font=("italic", 20)).place(x=500, y=350)
        self.e2 = Entry(top, width=40, show='*')
        self.e2.place(x=750, y=370)
        Button(top, text="Submit",command=self.view,font=("italic", 20)).place(x=700, y=450)

    def menu(self):
        top=Toplevel()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/1000_F_564973106_xO0n1BvNmsFy2Sj2SK2Uy2pzH3hDqeDy.jpg")
        image=image.resize((1600,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        btn=Button(top,text="INDIAN",command=self.indian,font=("italic",30)).place(x=150,y=100)
        image=Image.open("C:/Users/google/Desktop/samee/cuisine-food-india-indian-wallpaper-preview.jpg")
        image=image.resize((200,200),Image.Resampling.LANCZOS)
        image_resize=ImageTk.PhotoImage(image)
        self.image_reference1=image_resize
        lab1=Label(top,image=image_resize).place(x=130,y=250)
        btn=Button(top,text="ITALIAN",command=self.italian,font=("italic",30)).place(x=620,y=100)
        image=Image.open("C:/Users/google/Desktop/samee/images.jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize=ImageTk.PhotoImage(image)
        self.image_reference2=image_resize
        lab2=Label(top,image=image_resize).place(x=600,y=250)
        btn=Button(top,text="CHINESE",command=self.chinese,font=("italic",30)).place(x=1100,y=100)
        image=Image.open("C:/Users/google/Desktop/samee/5729.jpg_wh860.jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize=ImageTk.PhotoImage(image)
        self.image_reference3=image_resize
        lab3=Label(top,image=image_resize).place(x=1100,y=250)
    def indian(self):
        top = Toplevel()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/depositphotos_355565872-stock-photo-black-stone-food-background-vegetables.jpg")
        image=image.resize((1600,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        top.title("indian dishes")
        lab1 = Label(top, text="INDIAN DISHES",font=("MonoLisa",25))
        lab1.place(x=600, y=30)
        image = Image.open("C:/Users/google/Desktop/samee/360_F_161136674_NgVFcPtWfwLPY03NpJUrSiH9oDvma9Rn.jpg")
        images=image.resize((200,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(images)
        self.image_reference1 = image_resize
        lab2 = Label(top, image=image_resize).place(x=130,y=150)
        Label(top,text="IDLY",font=("MonoLisa",10)).place(x=200,y=420)
        Label(top,text="3 No.s",font=("MonoLisa",10)).place(x=200,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=180,y=520)
        image = Image.open("C:/Users/google/Desktop/samee/pngtree-dosa-is-sitting-on-a-plate-and-sauce-picture-image_3176179.jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(image)
        self.image_reference2 = image_resize
        lab3 = Label(top, image=image_resize).place(x=600, y=150)
        Label(top,text="DOSA",font=("MonoLisa",10)).place(x=750,y=420)
        Label(top,text="4 No.s",font=("MonoLisa",10)).place(x=750,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=730,y=520)
        image = Image.open("C:/Users/google/Desktop/samee/istockphoto-1265237643-612x612.jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(image)
        self.image_reference3 = image_resize
        lab4 = Label(top, image=image_resize).place(x=1100, y=150)
        Label(top,text="PONGAL",font=("MonoLisa",10)).place(x=1200,y=420)
        Label(top,text="1 No.s",font=("MonoLisa",10)).place(x=1200,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=1180,y=520)
   
    def italian(self):
        top = Toplevel()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/pngtree-summer-cool-drink-blue-refreshing-drink-psd-layered-master-background-picture-image_1068498.jpg")
        image=image.resize((1600,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        top.title("italian dishes")
        lab1 = Label(top, text="ITALIAN DISHES",font=("MonoLisa",25))
        lab1.place(x=600, y=30)
        image = Image.open("C:/Users/google/Desktop/samee/360_F_161136674_NgVFcPtWfwLPY03NpJUrSiH9oDvma9Rn.jpg")
        images=image.resize((200,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(images)
        self.image_reference1 = image_resize
        lab2 = Label(top, image=image_resize).place(x=130,y=150)
        Label(top,text="POLENTA",font=("MonoLisa",10)).place(x=190,y=420)
        Label(top,text="3 No.s",font=("MonoLisa",10)).place(x=200,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=180,y=520)
        image = Image.open("C:/Users/google/Desktop/samee/images (1).jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(image)
        self.image_reference2 = image_resize
        lab3 = Label(top, image=image_resize).place(x=600, y=150)
        Label(top,text="PASTA",font=("MonoLisa",10)).place(x=750,y=420)
        Label(top,text="4 No.s",font=("MonoLisa",10)).place(x=750,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=730,y=520)
        image = Image.open("C:/Users/google/Desktop/samee/risotto_17d23fafed8_large.jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(image)
        self.image_reference3 = image_resize
        lab4 = Label(top, image=image_resize).place(x=1100, y=150)
        Label(top,text="RISOTTO",font=("MonoLisa",10)).place(x=1190,y=420)
        Label(top,text="1 No.s",font=("MonoLisa",10)).place(x=1200,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=1170,y=520)
   
       

    def chinese(self):
        top = Toplevel()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/bamboo-menu-chinese-square-canvas-for-beach-vector-illustration-isolated-on-white-background-2H5EKA7.jpg")
        image=image.resize((1600,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        top.title("chinese dishes")
        lab1 = Label(top, text="CHINESE DISHES",font=("MonoLisa",25))
        lab1.place(x=600, y=30)
        image = Image.open("C:/Users/google/Desktop/samee/Chinese_Hot_Pot_In_Pot_1024x.jpg")
        images=image.resize((200,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(images)
        self.image_reference1 = image_resize
        lab2 = Label(top, image=image_resize).place(x=130,y=150)
        Label(top,text="HOT POT",font=("MonoLisa",10)).place(x=194,y=420)
        Label(top,text="3 No.s",font=("MonoLisa",10)).place(x=200,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=180,y=520)
        image = Image.open("C:/Users/google/Desktop/samee/images (2).jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(image)
        self.image_reference2 = image_resize
        lab3 = Label(top, image=image_resize).place(x=600, y=150)
        Label(top,text="WONTON SOUP",font=("MonoLisa",10)).place(x=700,y=420)
        Label(top,text="4 No.s",font=("MonoLisa",10)).place(x=730,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=700,y=520)
        image = Image.open("C:/Users/google/Desktop/samee/risotto_17d23fafed8_large.jpg")
        image=image.resize((250,200),Image.Resampling.LANCZOS)
        image_resize = ImageTk.PhotoImage(image)
        self.image_reference3 = image_resize
        lab4 = Label(top, image=image_resize).place(x=1100, y=150)
        Label(top,text="CHOW MEIN",font=("MonoLisa",10)).place(x=1185,y=420)
        Label(top,text="1 No.s",font=("MonoLisa",10)).place(x=1200,y=470)
        btn=Button(top,text="ORDER NOW",command=self.ordernow,activebackground="lightgreen",font=("MonoLisa",12)).place(x=1170,y=520)
    def ordernow(self):
        top = Toplevel()
        top.geometry("2000x2000")
        image = Image.open("C:/Users/google/Desktop/samee/7c31a9c1fbfac85e7c04cc61fa6b6ef7.jpg")
        image=image.resize((1400,1100),Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(image)
        background_label = Label(top, image=img)
        background_label.place(relwidth=1,relheight=1)
        background_label.image = img
        Label(top, text="food:", font=("Fira Code", 15)).place(x=100, y=65)
        self.e1 = Entry(top, width=40)
        self.e1.place(x=217, y=70)
        Label(top, text="quantity:", font=("Fira Code", 15)).place(x=100, y=115)
        self.e2 = Entry(top, width=40)
        self.e2.place(x=215, y=125)
        Label(top, text="Price:", font=("Fira Code", 15)).place(x=100, y=180)
        self.e3 = Entry(top, width=40)
        self.e3.place(x=215, y=190)
        Label(top, text="Name:", font=("Fira Code", 15)).place(x=100, y=250)
        self.e4 = Entry(top, width=40)
        self.e4.place(x=221, y=255)
        Label(top, text="Adrs/email:", font=("Fira Code", 15)).place(x=85, y=330)
        self.e5 = Entry(top, width=40)
        self.e5.place(x=230, y=335)
        Label(top, text="Phone no:", font=("Fira Code", 15)).place(x=100, y=410)
        self.e6 = Entry(top, width=40)
        self.e6.place(x=236 , y=422)
        btn = Button(top, text="SUBMIT",font=("Fira Code", 20),command=self.add)
        btn.place(x=360, y=580)
        btn = Button(top, text="VIEW DATA",font=("Fira Code", 20),command=self.view_data)
        btn.place(x=600, y=580)
        btn = Button(top, text="UPDATE",font=("Fira Code", 20),command=self.update)
        btn.place(x=870, y=580)
        btn = Button(top, text="DELETE",font=("Fira Code", 20),command=self.delete)
        btn.place(x=1100, y=580)
    def add(self):
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="food base"
        )
        cursor = db.cursor()
        sql = "INSERT INTO `booking`(`food`, `quantity`, `price`, `Name`, `adrs/email`, `Phone no`) VALUES  (%s, %s, %s, %s, %s, %s)"
        val = (self.e1.get(), self.e2.get(), self.e3.get(), self.e4.get(), self.e5.get(), self.e6.get())
        cursor.execute(sql, val)
        db.commit()
        print(cursor.rowcount, "record inserted")
        messagebox.showinfo("Success", "Added successfully")
    def view(self):
        top = Tk()
        top.geometry("2000x2000")
        f = Frame(top, bd=3, relief="solid", background="light blue", padx=10, pady=10)
        f.place(x=20, y=20, width=1500, height=660)
        btn = Button(top, text="DELETE",command=self.check_delete,font=("Arial", 20))
        btn.place(x=1000, y=580)
       
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="food base"
        )
        cursor = db.cursor()
        query = "SELECT * FROM `booking`"
        cursor.execute(query)
        result = cursor.fetchall()
        tree = ttk.Treeview(f)
        tree["columns"] = ("FOOD", "QUANTITY", "PRICE", "NAME", "ADRS/EMAIL", "PHONE NO")
        tree.heading("#0", text="FOOD")
        tree.heading("FOOD", text="FOOD")
        tree.heading("QUANTITY", text="QUANTITY")
        tree.heading("PRICE", text="PRICE")
        tree.heading("NAME", text="NAME")
        tree.heading("ADRS/EMAIL", text="ADRS/EMAIL")
        tree.heading("PHONE NO", text="PHONE NO")
        tree.column("#0", width=100, anchor='w')
        tree.column("FOOD", width=150, anchor='w')
        tree.column("QUANTITY", width=100, anchor='w')
        tree.column("PRICE", width=100, anchor='w')
        tree.column("NAME", width=150, anchor='w')
        tree.column("ADRS/EMAIL", width=200, anchor='w')
        tree.column("PHONE NO", width=150, anchor='w')
        for row in result:
            try:
                tree.insert("", "end", text=row[0], values=row[1:])
            except IndexError as e:
                print(f"Error inserting row {row}: {e}")
        tree.pack(fill="both", expand=True)
        tree.bind("<<TreeviewSelect>>", self.show_selected)
        top.mainloop()
    def view_data(self):
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="food base"
        )
        cursor = db.cursor()
        query = "SELECT * FROM `booking`"
        cursor.execute(query)
        result = cursor.fetchall()
       
        # Create a new Tkinter window to display data
        view_window = Toplevel()  # Use Toplevel to create a new window
        view_window.title("Data")
       
        # Define tree as an instance variable
        self.tree = ttk.Treeview(view_window)
        self.tree["columns"] = ("FOOD", "QUANTITY", "PRICE", "NAME", "ADRS/EMAIL", "PHONE NO")
        self.tree.heading("#0", text="FOOD")
        self.tree.heading("FOOD", text="FOOD")
        self.tree.heading("QUANTITY", text="QUANTITY")
        self.tree.heading("PRICE", text="PRICE")
        self.tree.heading("NAME", text="NAME")
        self.tree.heading("ADRS/EMAIL", text="ADRS/EMAIL")
        self.tree.heading("PHONE NO", text="PHONE NO")
       
        for row in result:
            try:
                self.tree.insert("", "end", text=row[0], values=(row[0], row[1], row[2], row[3], row[4], row[5]))
            except IndexError as e:
                print(f"Error inserting row {row}: {e}")

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.show_selected)
        view_window.mainloop()
   
    def show_selected(self, event):
        # Access the selected item
        selected_item = self.tree.focus()
        if selected_item:
            values = self.tree.item(selected_item, 'values')
            if values:
                self.e1.delete(0, END)
                self.e2.delete(0, END)
                self.e3.delete(0, END)
                self.e4.delete(0, END)
                self.e5.delete(0, END)
                self.e6.delete(0, END)
               
                # Insert values into the entry fields
                for i, entry in enumerate([self.e1, self.e2, self.e3, self.e4, self.e5, self.e6]):
                    entry.insert(0, values[i] if i < len(values) else "")
        else:
            messagebox.showwarning("Warning", "No item selected")

    def update(self):
        # Retrieve values from entries
        food = self.e1.get().strip()
        quantity = self.e2.get().strip()
        price = self.e3.get().strip()
        name = self.e4.get().strip()
        email = self.e5.get().strip()
        phone_no = self.e6.get().strip()

        # Basic validation
        if not phone_no:
            messagebox.showwarning("Validation Error", "Phone number is required")
            return

        try:
            # Establish database connection
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="food base"
            )
            cursor = db.cursor()

            # Prepare SQL query
            sql = """UPDATE `booking`
                     SET `food` = %s, `quantity` = %s, `Price` = %s, `Name` = %s, `Adrs/email` = %s
                     WHERE `Phone no` = %s"""
            val = (food, quantity, price, name, email, phone_no)

            # Execute and commit changes
            cursor.execute(sql, val)
            db.commit()

            # Feedback to user
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", "Record updated successfully")
            else:
                messagebox.showinfo("Info", "No record found with the given phone number")

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"An error occurred: {err}")
            print("Error:", err)
        finally:
            # Close database connection
            if db.is_connected():
                cursor.close()
                db.close()

    def delete(self):
        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="food base"
            )
            cursor = db.cursor()

         
            sql = "DELETE FROM `booking` WHERE `Name` = %s"

            cursor.execute(sql, (self.e4.get(),))
            db.commit()
           
            print(cursor.rowcount, "record(s) deleted")
            messagebox.showinfo("Success", "Record deleted successfully")

        except mysql.connector.Error as err:
            print("Error:", err)
            messagebox.showerror("Error", f"An error occurred: {err}")

        finally:
            if db.is_connected():
                cursor.close()
                db.close()
    def check_login(self):
        if self.e1.get() == "User" and self.e2.get() == "012":
            messagebox.showinfo("Success","login successfully")
            obj.menu()
    def login (self):
        if self.e1.get() == "Admin" and self.e2.get() == "012":
            messagebox.showinfo("Success","login successfully")
            obj.view()
    def check_delete(self):
        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="food base"
            )
            cursor = db.cursor()

         
            sql = "DELETE FROM `booking` WHERE `Models` = %s"

            cursor.execute(sql, (self.e1.get(),))
            db.commit()
           
            print(cursor.rowcount, "record(s) deleted")
            messagebox.showinfo("Success", "Record deleted successfully")

        except mysql.connector.Error as err:
            print("Error:", err)
            messagebox.showerror("Error", f"An error occurred: {err}")

        finally:
            if db.is_connected():
                cursor.close()
                db.close()

   
if __name__ == "__main__":
    obj = Main()
    obj.module()

