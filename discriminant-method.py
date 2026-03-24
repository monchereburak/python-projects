import  math as m 
def discriminant ():
 a=input("Please enter first coefficient\n")
 if a=="0":
  print("First coefficient can not be equal to 0\n" )
  return#
 b=input("Please enter second coefficient\n")
 c=input("Please enter last coefficient\n")
 d=m. pow(int(b),2)
 delta=int(d)-4*int(a)*int(c)
 print(f"Delta= {delta}")
 if delta>0:
  print("Two real roots\n")
 elif delta<0 :
  print("No real roots\n")
 else:
   print ("A single real root\n")
discriminant ()
