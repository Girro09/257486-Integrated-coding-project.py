import streamlit as st

from IMS import Product, Inventory, Supplier, Sales, Database, inventory, sales
from datetime import datetime, timedelta

st.set_page_config(
    page_title = "SyNcShelf IMS",
    page_icon = "📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# MAIN DASHBOARD

st.title("SyNcShelf Inventory Management System")

st.subheader("Inventory Management System (IMS)")

st.write("Welcome to SyNcShelf!")

st.success("Application loaded successfully.")

st.divider()

# SIDEBAR NAVIGATION
st.sidebar.title("SyNcShelf Main Menu")

menu = st.sidebar.selectbox("Select a Management Field", [
    
    "Dashboard",
    "Product Management",
    "Supplier Management",
    "Low Stock Management",
    "Sales Management",
    "Reporting",
])

# DASHBOARD SECTION

if menu == "Dashboard":
    st.header("Dashboard")
    st.write("Welcome to SyNcShelf IMS.")
    
    st.write("This is the inventory Overview")
    
    st.metric("Total Products", len(inventory.products))
    
    
    total_stock = sum(
        product.quantity for product in inventory.products
    )
    
    total_categories = len(set(product.category for product in inventory.products))
    
    low_stock = sum( 1 for product in inventory.products if product.quantity < 10)
    
    #SUMMARY CARDS
    col1, col2, col3, col4 = st.columns(4)
    
    col1.metric("Total Products", len(inventory.products))
    col2.metric("Total Stock Units", total_stock)
    col3.metric("Low Stock Products", low_stock)
    col4.metric("Categories", total_categories)
    
    st.divider()
    
    # STOCK DISTRIBUTION BY CATEGORY
    st.subheader("Stock Distribution by Category")
    category_stock = {}
    
    for product in inventory.products:
        
        category = product.category
        
        if category in category_stock:
            
            category_stock[category] = category_stock[category] + product.quantity
            
        else:
            category_stock[category] = product.quantity    
            
    st.bar_chart(category_stock)

#PRODUCT MANAGEMENT SECTION
elif menu == "Product Management":
    st.header("Product Management")
    st.write("View and Manage your existing products here.")
    
    product_data = []
    
    for product in inventory.products:
        product_data.append({
            "Product ID": product.product_id,
            "Product Name": product.product_name,
            "Category": product.category,
            "Price": product.price,
            "Quantity": product.quantity,
        })
        
    st.dataframe(product_data,
    use_container_width=True,
    hide_index=True,)
    
    
    # ADD PRODUCT
    
    st.divider() ################ 1st divider
    
    st.subheader("Add New Product")
    
    with st.form("add_product_form"):
        
        product_id = st.text_input("Product ID")
        product_name = st.text_input("Product Name")
        category = st.selectbox("Category", ["Household_products", "Stationery", "Convenience_products"])
        
        price = st.number_input("Price (R)", min_value=0.0, step=0.01)
        quantity = st.number_input("Quantity", min_value=0, step=1)
        
        submit = st.form_submit_button("Add Product")
        
        if submit:
            
            if product_id and product_name:
                
                new_product = Product(
                    product_id, product_name, category, price, quantity
            )
            
            inventory.add_product(new_product)
            
            st.success("Product successfully added!")
            
            st.rerun()
            
        else:
            st.error("Please enter the Product ID and Product Name.")
            
            st.divider() ################### 2nd divider
            
            st.subheader("Update Product")

    if inventory.products:

        product_names = [
            product.product_name for product in inventory.products
        ]

        selected_product = st.selectbox(
            "Select Product to Update",
            product_names,
            key="update_product"
        )

        selected_item = next(
            product for product in inventory.products
            if product.product_name == selected_product
        )

        update_option = st.selectbox(
            "What would you like to update?",
            ["Price", "Quantity"]
        )

        if update_option == "Price":
            new_value = st.number_input(
                "Enter New Price (R)",
                min_value=0.0,
                value=float(selected_item.price)
            )
        else:
            new_value = st.number_input(
                "Enter New Quantity",
                min_value=0,
                value=int(selected_item.quantity),
                step=1
            )

        if st.button("Update Product"):
            
            if update_option == "Price":
                selected_item.price = new_value
            else:
                selected_item.quantity = new_value

            st.success("Product successfully updated!")
            st.rerun()

    else:
        st.info("There are no products available to update.")
        
        
# SUPPLIER MANAGEMENT SECTION

elif menu == "Supplier Management":
    
    st.subheader("Supplier Management")
    st.write("Manage your suppliers and their information here.")
    
    supplier_data = []
    
    for supplier in inventory.suppliers:   
        supplier_data.append({
            "Supplier ID": supplier.supplier_id,
            "Supplier Name": supplier.supplier_name,
            "Products IDs": ", ".join(supplier.product_ids),
            "Contact": supplier.contact
        })
    st.dataframe(
            supplier_data, 
            use_container_width=True, 
            hide_index=True
        )
    
    st.divider()
     
    st.subheader("Add New Supplier")

    with st.form("add_supplier_form"):

        supplier_id = st.text_input("Supplier ID")
        supplier_name = st.text_input("Supplier Name")
        product_ids = st.text_input(
            "Product IDs (separate multiple IDs with commas)"
        )
        contact = st.text_input("Contact Number")

        submit_supplier = st.form_submit_button("Add Supplier")

        if submit_supplier:

            if supplier_id and supplier_name and product_ids and contact:

                product_id_list = [
                    product_id.strip()
                    for product_id in product_ids.split(",")
                ]

                new_supplier = Supplier(
                    supplier_id,
                    supplier_name,
                    product_id_list,
                    contact
                )

                inventory.add_supplier(new_supplier)

                st.success("Supplier successfully added!")

                st.rerun()

            else:
                st.error("Please complete all supplier fields.")

    
# LOW STOCK MANAGEMENT SECTION

elif menu == "Low Stock Management":

    st.header("Low Stock Management")
    st.write("Monitor products that need restocking.")

    low_stock_products = []

    for product in inventory.products:
        if product.quantity < 10:
            low_stock_products.append({
                "Product ID": product.product_id,
                "Product Name": product.product_name,
                "Category": product.category,
                "Available Quantity": product.quantity
            })

    if low_stock_products:
        st.warning("Some products are running low on stock.")

        st.dataframe(
            low_stock_products,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("All products have sufficient stock levels.")

    
    
    
    
# SALES MANAGEMENT SECTION
elif menu == "Sales Management":
    st.subheader("Sales Management")
    st.write("Record and Manage your sales and transactions here.")
    
    st.divider()

    # RECORD A SALE
    st.subheader("Record New Sale")

    if inventory.products:

        product_names = [
            product.product_name for product in inventory.products
        ]

        selected_product = st.selectbox(
            "Select Product",
            product_names
        )

        selected_item = next(
            product for product in inventory.products
            if product.product_name == selected_product
        )

        st.write("Available Stock:", selected_item.quantity)
        st.write("Selling Price: R", selected_item.price)

        if selected_item.quantity > 0:

            with st.form("record_sale_form"):

                quantity_sold = st.number_input(
                    "Quantity Sold",
                    min_value=1,
                    max_value=int(selected_item.quantity),
                    value=1,
                    step=1
                )

                submit_sale = st.form_submit_button("Record Sale")

                if submit_sale:

                    total = sales.calculate_total(
                        selected_item,
                        quantity_sold
                    )

                    selected_item.quantity -= quantity_sold

                    sales.sales_records.append({
                        "product": selected_item.product_name,
                        "quantity": quantity_sold,
                        "total": total
                    })

                    st.success("Sale successfully recorded!")

                    st.write("Total Amount: R", total)
                    st.write(
                        "Remaining Stock:",
                        selected_item.quantity
                    )

        else:
            st.warning("This product is out of stock.")

    else:
        st.info("No products are currently available.")

    # VIEW SALES RECORDS
    st.divider()
    st.subheader("Sales History")

    if sales.sales_records:

        sales_data = []

        for sale in sales.sales_records:
            sales_data.append({
                "Product": sale["product"],
                "Quantity Sold": sale["quantity"],
                "Total Amount (R)": sale["total"]
            })

        st.dataframe(
            sales_data,
            use_container_width=True,
            hide_index=True)

    
# REPORTING SECTION
elif menu == "Reporting":

    st.header("Business Reports")
    st.write("View sales performance and inventory information.")

    # CALCULATE SALES TOTALS

    total_revenue = 0
    total_units_sold = 0
    total_transactions = len(sales.sales_records)

    today = datetime.now().date()

    week_start = today - timedelta(days=today.weekday())

    daily_sales = []
    weekly_sales = []

    sales_by_product = {}

    for sale in sales.sales_records:

        total_revenue += sale["total"]
        total_units_sold += sale["quantity"]

        product_name = sale["product"]

        if product_name in sales_by_product:
            sales_by_product[product_name]["quantity"] += sale["quantity"]
            sales_by_product[product_name]["revenue"] += sale["total"]

        else:
            sales_by_product[product_name] = {
                "quantity": sale["quantity"],
                "revenue": sale["total"]
            }

        sale_date = sale.get("date")

        if sale_date:

            if sale_date.date() == today:
                daily_sales.append(sale)

            if week_start <= sale_date.date() <= today:
                weekly_sales.append(sale)

    # OVERALL SALES SUMMARY

    st.subheader("Overall Sales Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"R {total_revenue:.2f}")
    col2.metric("Units Sold", total_units_sold)
    col3.metric("Transactions", total_transactions)

    # DAILY SALES REPORT

    st.divider()
    st.subheader("Daily Sales Report")

    daily_revenue = sum(sale["total"] for sale in daily_sales)
    daily_units = sum(sale["quantity"] for sale in daily_sales)

    col4, col5 = st.columns(2)

    col4.metric("Today's Revenue", f"R {daily_revenue:.2f}")
    col5.metric("Today's Units Sold", daily_units)

    # WEEKLY SALES REPORT

    st.divider()
    st.subheader("Weekly Sales Report")

    weekly_revenue = sum(sale["total"] for sale in weekly_sales)
    weekly_units = sum(sale["quantity"] for sale in weekly_sales)

    col6, col7 = st.columns(2)

    col6.metric("This Week's Revenue", f"R {weekly_revenue:.2f}")
    col7.metric("This Week's Units Sold", weekly_units)

    # SALES BY PRODUCT

    st.divider()
    st.subheader("Sales by Product")

    if sales_by_product:

        sales_data = []

        for product_name, details in sales_by_product.items():

            sales_data.append({
                "Product": product_name,
                "Quantity Sold": details["quantity"],
                "Revenue (R)": details["revenue"]
            })

        st.dataframe(
            sales_data,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            sales_data,
            x="Product",
            y="Revenue (R)"
        )

    else:
        st.info("No sales data available yet.")

    # INVENTORY SUMMARY

    st.divider()
    st.subheader("Inventory Summary")

    total_products = len(inventory.products)

    total_stock = sum(
        product.quantity for product in inventory.products
    )

    low_stock_count = sum(
        1 for product in inventory.products
        if product.quantity < 10
    )

    col8, col9, col10 = st.columns(3)

    col8.metric("Total Products", total_products)
    col9.metric("Total Stock Units", total_stock)
    col10.metric("Low Stock Products", low_stock_count)

    
# ADD PRODUCT MANAGEMENT FUNCTIONALITIES HERE