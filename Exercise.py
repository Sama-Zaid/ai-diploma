name = input("Enter Your Name : ")
Distance = float(input("How Far are you (in km) : "))
Cost = float(input("How much you Payed : "))
Membership = bool(int(input("Are you a member ? (0:No , 1:Yes): ")))

fee = 15 + 4 * Distance
total = fee + Cost

print(f"\n Customer Name: {name} \n Membership: {Membership} \n In Distance of {Distance:.2f} km \n Your Total with Fees is {total:.2f} EGP \n")

for a in range(4):
  print("A")
  for b in range(3):
    print("B")
  print("C")


