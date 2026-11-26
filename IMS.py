# IMPORTING LIBRARIES
import sqlite3
from datetime import datetime

#1 PRODUCT CLASS
class Product:

  def __init__(self, product_id, product_name, category, price, quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.category = category
        self.price = price
        self.quantity = quantity

product1 = Product("BM021", "Bread", "Convenience_products", 35, 13)
product2 = Product("BM022", "Braai_Coal_10kg", "Convenience_products", 180, 20)
product3 = Product("BM023", "Parmalat_FullCream_Milk2L", "Convenience_products", 45, 25)
product4 = Product("BM024", "Sunlight_Dishwashing_liquid", "Household_products", 58, 11)
product5 = Product("BM025", "A4Book", "Stationery", 45, 40)
product6 = Product("BM026", "Stapler", "Stationery", 85, 12)
product7 = Product("BM027", "Mop", "Household_products", 150, 26)
product8 = Product("BM028", "Toaster", "Household_products", 750, 52)
product9 = Product("BM029", "countertop_stove", "Household_product", 850, 48)
product10 = Product("BM030", "Book_CoversA4", "Stationery", 50, 50)


# 2. SUPPLIER CLASS
class Supplier:

  def __init__(self, supplier_id, supplier_name, product_ids, contact = "None"):
        self.supplier_id = supplier_id
        self.supplier_name = supplier_name
        self.product_ids = product_ids
        self.contact = contact

supplier1 = Supplier("SUP001", "Kroukamps_Distribution", ["BM021"], "0743808382")
supplier2 = Supplier("SUP002", "Hoxies_Fine_Foods", ["BM022"], "031 466 5378 / 031 466 5374")
supplier3 = Supplier("SUP003", "Malans_Dairy", ["BM023"], "021 872 8868")
supplier4 = Supplier("SUP004", "Erom_Wholesalers", ["BM024", "BM027"], "011 768 6285" )
supplier5 = Supplier("SUP005", "Trefoil_Stationery", ["BM025", "BM026", "BM030"], "021 551 1163")
supplier6 = Supplier("SUP006", "Ample_Success", ["BM028", "BM029"], "Not_verified")
        
# SUPPLIER LIST        
suppliers = [supplier1,
             supplier2,
             supplier3,
             supplier4,
             supplier5,
             supplier6]
        
def view_suppliers():
      print("\n========== SUPPLIER =======")

      for supplier in suppliers:
        print("Supplier ID:", supplier.supplier_id)
        print("Supplier Name:", supplier.supplier_name)
        print("Products Supplied:",supplier.product_ids)
        print("Contact Details:", supplier.contact)
        print("---------------------------------------")
        
def search_supplier():
  search_id = input("\n Enter Supplier ID").strip().upper()
  for supplier in suppliers:
    if supplier.supplier_id == search_id:
        print("\n======== SUPPLIER FOUND ==========")
        print("Supplier ID:", supplier.supplier_id)
        print("Supplier Name:", supplier.supplier_name)
        print("Products Supplied:", supplier.product_ids)
        print("Contact Details:", supplier.contact)
        print("-------------------------------------")
        
        return
  print("\nSupplier not found")
  
#ADDING SUPPLIER INFORMATION
def add_supplier(self):
  print("\n======== ADD NEW SUPPLIER========")
  supplier_id = input("Enter Supplier ID: ").strip().upper()
  
  # SYSTEM RUNNING EXISTING SUPPLIER CHECK
  for supplier in suppliers:
    if supplier.supplier_id == supplier_id:
      print("\nSupplier ID already exists.")
      return
    
  supplier_name = input("Enter Supplier Name: ").strip()
  contact = input("Enter Contact Details: ").strip()
  product_ids = input("Enter Product IDs (seperate with commas): ").strip()
  
  #CHANGING PRODUCT IDs INTO A LIST
  product_ids = [product.strip().upper() for product in product_ids.split(",") if product.strip()]
 
 #CREATING NEW SUPPLIER OBJECT
  new_supplier = Supplier(supplier_id, supplier_name, product_ids, contact)
 
#ADDING SUPPLIER TO THE SUPPLIER LIST
  suppliers.append(new_supplier)

  print("\nSupplier successfully added!")
  print("Supplier ID:", new_supplier.supplier_id)
  print("Supplier Name:", new_supplier.supplier_name)                        

# 3. LOW INVENTORY MANAGEMENT
class Inventory:
  def __init__(self, initial_product="None"):
      self.products = []
      self.suppliers = []


  def add_product(self, product):
      self.products.append(product)
  
  def add_supplier(self, supplier):
      self.suppliers.append(supplier)    


  def view_products(self):
      for product in self.products:
        
        print("Product ID: ", product.product_id)
        print("Product Name:", product.product_name)
        print("Category:", product.category)
        print("Product Found")
        print("Price: R", product.price)
        print("Available Quantity:", product.quantity)
        print("----------------------------------------")
     
    #PRODUCT UPDATING
  def update_product(self):
    
      product_name = input("Enter the product name to intitalize update")

      for product in self.products:
        
          if product.product_name == product_name:
          
             print("Product Found")
             print("1. Update Price")
             print("2. Update Quantity")


             choice = input("Select an option:")
         
          if choice == "1":
                new_price = float(input("Enter the new price: "))
                product.price = new_price
 

          elif choice == "2":
                 new_quantity = int(input("Enter new quantity number: "))
                 product.quantity = new_quantity


          else:
                print("Invalid option")
         
      print("Product not found")
         
     #DELELTING PRODUCTS    
  def delete_product(self):
      product_name = input("Enter the product name to delete: ")


      for product in self.products:
        if product.product_name == product_name:
            self.products.remove(product)
            print("Product successfully deleted")
           
            return


      print("Product not found")


  def check_stock(self):
      minimum_stock = 10


      for product in self.products:
        print("Product", product.product_name)
        print("Available quantity:", product.quantity)


        if product.quantity < minimum_stock:
          print("LOW STOCK ALERT!")
        print("-----------------------------")
         
# CREATE INVENTORY AND ADD EXISTING PRODUCT
inventory = Inventory()

inventory.add_product(product1)
inventory.add_product(product2)
inventory.add_product(product3)
inventory.add_product(product4)
inventory.add_product(product5)
inventory.add_product(product6)
inventory.add_product(product7)
inventory.add_product(product8)
inventory.add_product(product9)
inventory.add_product(product10)

inventory.add_supplier(supplier1)
inventory.add_supplier(supplier2)
inventory.add_supplier(supplier3)
inventory.add_supplier(supplier4)
inventory.add_supplier(supplier5)
inventory.add_supplier(supplier6)  

# 4. SALES MANAGEMENT CLASS
class Sales:
  
  def __init__(self, inventory):
    self.inventory = inventory
    self.sales_records = []

#RECORDING A SALE
  def record_sale(self):
    
      product_name = input("Enter the product name sold: ")

      for product in self.inventory.products:
        
          if product.product_name == product_name:
              print("Product found!")
              print("Available stock:", product.quantity)

          quantity = int(input("Enter quantity to sell: "))

          if quantity <= 0:
              print("Please enter a valid quantity.")
              return

          if quantity > product.quantity:
            print("Insufficient stock!")
            return
          
          total = self.calculate_total(product, quantity)
        
          product.quantity -= quantity
        
          self.sales_records.append({
            "product": product_name,
            "quantity": quantity,
            "total": total,
            "date": datetime.now()
          })

          print("Sale successfully recorded!")
          print("Total amount: R", total)
          print("Remaining stock", product.quantity)


          return 
            
      print("Product not found")
  
#CALCULATING THE TOTAL

  def calculate_total(self, product, quantity):
        total = product.price * quantity
        return total
      
#VIEWING THE SALE

  def view_sales(self):
    
      if not self.sales_records:
          print("No sales record captured")
          return

      for sale in self.sales_records:
          print("Product:", sale["product"])
          print("Quantity sold:", sale["quantity"])
          print("Total:", sale["total"])
          print("Date:", sale["date"])
          print("-------")           

# 5. DATABASE CLASS

import sqlite3

class Database:

  def __init__(self):
      self.connection = None
      self.cursor = None       

# 5. DATABASE CLASS

import sqlite3

class Database:

  def __init__(self):
      self.connection = None
      self.cursor = None

  # CONNECTED DATABASE
  
  def connect(self):
      self.connection = sqlite3.connect("BrightMart.db")
      self.cursor = self.connection.cursor()
     
      print("Database connected successfully!")
 
# TABLES CREATED FOR THE DATABASE
  def create_tables(self):  
     
#  BRIGHTMARTS PRODUCT TABLE
      self.cursor.execute("""
     
      CREATE TABLE IF NOT EXISTS Products(
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT NOT NULL,
        price REAL NOT NULL,
        quantity INTEGER NOT NULL)
        """)

# SUPPLIER TABLE
      self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Suppliers(
          supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
          supplier_name TEXT NOT NULL,
          contact TEXT)
          """)

# SALES TABLE
      self.cursor.execute("""
          CREATE TABLE IF NOT EXISTS Sales(
          sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
          product_name TEXT NOT NULL,
          quantity_sold INTEGER NOT NULL,
          total REAL NOT NULL)
          """)
      self.connection.commit()
      print("Database tables created successfully!")
      
      

  #INITIALIZATION OF THE SYSTEM OBJECTS
  
sales = Sales(inventory)
  
database = Database()
  
database.connect()
  
database.create_tables()
  
#MAIN MENU    

def main_menu():  
  
  while True:

        print("\n=============================================")
        print("              SyNcShelf IMS")
        print("=============================================")


        print("1. Product Management")
        print("2. Supplier Mmanagement")
        print("3. Low Stock Management")
        print("4. Sales Management")
        print("5. Reporting")
        print("6. Exit")

        staff_selection = input("\n Select Management Field: ")

        if staff_selection == "1":
            print("Product Management selected")

        elif staff_selection == "2":
            print("Supplier Management selected")

        elif staff_selection == "3":
            print("Low Inventory Management selected")

        elif staff_selection == "4":
            print("Sales Management selected")

        elif staff_selection == "5":
            print("Reports selected")

        elif staff_selection == "6":
            print("Exiting SyNcShelf, Inventory changes saved.Thanks for managing your inventory with SyNcShelf.")
            break

        else:
 
            print("Unrecognized option. Please try again.")
            
            
# RUNNING THE MAIN MENU
if __name__ == "__main__":
    main_menu()


