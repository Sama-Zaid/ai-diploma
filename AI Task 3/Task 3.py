# Step 1
customers = ["Ahmed" , "Sara" , "Omar" , "Mona" , "Ali" , "Nour" , "Youssef" , "Hana" , "Khaled" , "Mariam" , "Hassan" , "Laila"]

scores = [91 , 45 , 78 , 66 , 88 , 30 , 72 , 95 , 51 , 60 , 84 , 39]


# Step 2
risk_level = []

for n , s in zip(customers , scores):
  if s >= 85:
    risk_level.append("High")
  elif s >= 60 and s <= 84:
    risk_level.append("Medium")
  elif s < 60 :
    risk_level.append("low") 


# Step 3
high_risk_num = 0
medium_risk_num = 0
low_risk_num = 0
total_risk_score = 0

for cn , rs , rl in zip(customers , scores , risk_level):
  total_risk_score += rs
  if rl == "High":
    high_risk_num += 1
  elif rl == "Medium":
    medium_risk_num += 1
  else:
    low_risk_num += 1  

average_risk_score = total_risk_score / len(scores)


# Step 4
Highest_score_name = customers[0]
Highest_score = scores[0]

lowest_score_name = customers[0]
lowest_score = scores[0]

for ln , ls in zip(customers , scores):
  if ls < lowest_score:
    lowest_score = ls
    lowest_score_name = ln

  if ls > Highest_score:
    Highest_score = ls
    Highest_score_name = ln

  


# Step 5
print("=============CUSTOMER RISK REPORT=============")
print("Name      Score      Risk")
print("-----------------------------------------------")

for lname , lscore , lrisk in zip(customers , scores , risk_level):
  print(f"{lname}      {lscore}      {lrisk}")

print("================ SUMMARY ================")

print(f"Number of High risks : {high_risk_num}")
print(f"Number of Medium risks : {medium_risk_num}")
print(f"Number of low risks : {low_risk_num}")
print(f"Average Risk Score : {average_risk_score: .2f}")
print(f"\nHighest : {Highest_score_name}  {Highest_score} \nLowest : {lowest_score_name}  {lowest_score}")


# Step 6


while True :
 print("\n====================== MENU ======================")
 print("1. Show All Customers \n2. Search for a Customer \n0. Exit")
 choice = int(input("\nEnter Your Choice Please : "))

 if choice == 0 :
  print("You have Exited !")
  break

 elif choice == 1 :
  for num , dn in enumerate(customers , start=1):
    print(f"{num}. {dn}")
  break

 elif choice == 2 :
    search_key = input("Enter the Name You are Searching for her/his Score : ")
    for searched_n , n_score in zip(customers , scores):
      if searched_n == search_key:
        print(f"Customer score = {n_score}")
        break 
    else:
      print("Customer Doesn't Exist !") 
      break
   
 else:
    print("Invalid Choice , Try Again !")

 
