orders = [
    {
        "id": 101,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "Mouse", "quantity": 2, "price": 250}
        ]
    },
    {
        "id": 102,
        "customer": "Sara",
        "city": "Cairo",
        "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
    },
    {
        "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
    },
    {
        "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]
    },
    {
        "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
    }
]

# Task 1
unique_customer_names = set()
unique_cities = set()
unique_product_names = set()

customers_num = 0
cities_num = 0
products_num = 0

for order in orders:
  unique_customer_names.add(order["customer"])
  unique_cities.add(order["city"])
  for product in order["items"]:
    unique_product_names.add(product["name"])

print(f"Unique Customers : {unique_customer_names}")
print(f"Unique Cities : {unique_cities}")
print(f"Unique Products : {unique_product_names}")
print()
print("Number of Customers : " , len(unique_customer_names))
print("Number of Cities : " , len(unique_cities))
print("Number of Products : " , len(unique_product_names))
print()


# Task 2
order_summary = [(101 , "Ahmed" , "Alexandria") , (102 , "Sara" , "Cairo") , (103 , "Ahmed" , "Alexandria") , (104 , "Omar" , "Giza") , (105 , "Mona" , "Cairo")]

print("------------- ORDERS SUMMARY -------------")
for s in order_summary:
 i , n , c = s
 print(f"{i} - {n} - {c}")


# Task 3
orders_prices = {}
total_revenue = 0

for order in orders:
  total_price = 0
  for item_price in order["items"]:
    total_price += item_price["quantity"] * item_price["price"]
  orders_prices[order["id"]] = total_price
  total_revenue += total_price

print(f"\nID , Total Price : {orders_prices}")
print(f"Total Revenue : {total_revenue} EGP \n")


# Task 4
customer_total_spending = {}
for order in orders:
  customer_total = 0
  if order["customer"] in customer_total_spending:
    for item_price in order["items"]:
        customer_total += item_price["quantity"] * item_price["price"]
    customer_total_spending[order["customer"]] += customer_total
  else:
    for item_price in order["items"]:
            customer_total += item_price["quantity"] * item_price["price"]
    customer_total_spending[order["customer"]] = customer_total  

print(f"Customer Name , Total spent : {customer_total_spending} \n")


# Task 5
orders_id_above_1000 = [order for order in orders_prices if orders_prices[order] > 1000]
orders_to_cairo = [order["id"] for order in orders if order["city"] == "Cairo"]
customers_above_1000 = { order : customer_total_spending[order] for order in customer_total_spending if customer_total_spending[order] > 1000}

print(f"Orders Id above 1000 EGP : {orders_id_above_1000}")
print(f"Orders Id Sent To Cairo : {orders_to_cairo}")
print(f"Customers' Total above 1000 EGP (Customer Name , Total) : {customers_above_1000}\n")


# Task 6
ranked_customers = sorted(customer_total_spending.items() , key=lambda e:e[1],  reverse=True)

print("======== CUSTOMERS RANK ========")
print("Rank     Name     Total Spent")
print("-------------------------------")

for r , level in enumerate(ranked_customers , start= 1):
   print(f"{r}  :   " ,end=" ")
   for l in level :
      print(l , end="     ")
   print()   

