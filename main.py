from tkinter import *
from tkinter import ttk
from docxtpl import DocxTemplate
import datetime


#function for clearing items on the invoice
def clear_item():
	qty_spinbox.delete(0,"end")
	qty_spinbox.insert(0,"1")
	desc_entry.delete(0,"end")
	unit_spinbox.delete(0,"end")
	unit_spinbox.insert(0,"0.0")


#function for generating a new invoice
def clear_all():
	firstname_entry.delete(0,"end")
	lastname_entry.delete(0,"end")
	phone_entry.delete(0,"end")
	clear_item()
	tree.delete(*tree.get_children())

	invoice_list.clear()


#function for storing details provided in a loop
invoice_list = []
def add_item():
	qty = int(qty_spinbox.get())
	desc = desc_entry.get()
	price = float(unit_spinbox.get())
	total = qty*price
	invoice_item = [qty, desc, price, total]

	tree.insert('',0,value = invoice_item)
	clear_item()

	invoice_list.append(invoice_item)

# function for generating invoice, inserting details and adding invoice name.
def generate_inv():
	doc= DocxTemplate("inv.docx")
	name = firstname_entry.get()+" "+lastname_entry.get()
	phone = phone_entry.get()
	subtotal = sum(item[3] for item in invoice_list)
	salestax = 0.1
	total = subtotal*(1-salestax)


	doc.render({"name":name,
			"date":datetime.datetime.now().strftime("%d-%m-%Y"),
			"phone":phone,
			"invoice_list": invoice_list,
			"subtotal":subtotal,
			"salestax":str(salestax*100)+"%",
			"total":total})

	doc_name = "new_invoice" + datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S") + ".docx"
	doc.save(doc_name)


win = Tk()
win.title("AUTOMATED INVOICE GENERATOR")


#creating a  frame
frame = Frame(win) 
frame.pack(pady=10, padx=20)


#setting geometry
win.geometry("900x450")

#creating First name box
firstname_label = ttk.Label(frame, text="First Name")
firstname_label.grid(row = 0, column = 0)
firstname_entry = ttk.Entry(frame)
firstname_entry.grid(row = 1, column = 0)

#Creating Last name box
lastname_label = ttk.Label(frame, text="Last Name")
lastname_label.grid(row = 0, column = 1)
lastname_entry = ttk.Entry(frame)
lastname_entry.grid(row = 1,column =1)

#creating phone box
phone_label= ttk.Label(frame,text="Phone")
phone_label.grid(row = 0, column = 2)
phone_entry = ttk.Entry(frame)
phone_entry.grid(row = 1, column =2)

#creating qty box
qty_label= ttk.Label(frame,text="Quantity")
qty_label.grid(row = 2, column = 0)
qty_spinbox = ttk.Spinbox(frame, from_=1, to =100)
qty_spinbox.grid(row = 3, column =0)

#creating description box
desc_label= ttk.Label(frame,text="Description")
desc_label.grid(row = 2, column = 1)
desc_entry = ttk.Entry(frame)
desc_entry.grid(row = 3, column =1)

#creating unit price box
unit_label= ttk.Label(frame,text="Unit Price")
unit_label.grid(row = 2, column = 2)
unit_spinbox = ttk.Spinbox(frame,from_=0.0, to =100, increment=0.5)
unit_spinbox.grid(row = 3, column =2)

#creating add item button 
add_item_btn = ttk.Button(frame, text="Add item", command = add_item)
add_item_btn.grid(row = 4, column = 2, pady = 5)


#creating tree view
columns = ('qty', 'desc', 'price', 'total')
tree = ttk.Treeview(frame, columns=columns, show="headings")
tree.grid(row=5, column=0, columnspan=3, padx=20, pady=10)
tree.heading('qty',text='Qty')
tree.heading('desc',text='Description')
tree.heading('price',text='Price')
tree.heading('total',text='Total')

#creating save invoice button and new invoice button
save_inv_btn = ttk.Button(frame,text = "Generate invoice", command = generate_inv)
save_inv_btn.grid(row=6, column =0, columnspan=3, sticky ="news" ,padx=20, pady=5)
new_inv_btn = ttk.Button(frame,text = "New invoice", command = clear_all)
new_inv_btn.grid(row=7, column =0, columnspan=3, sticky ="news" ,padx=20, pady=5)


win.mainloop() 