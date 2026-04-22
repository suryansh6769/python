Amount = int(input("entre the amount"))
note100 = Amount//100
Amount = Amount%100

note50 = Amount//50
Amount = Amount%50

note10 = Amount//10
Amount = Amount%10

note5 = Amount//5
Amount = Amount%5

note2 = Amount//2
Amount = Amount%2

note1 = Amount//1 

print("100 rupees",note100)
print("50 rupees",note50)
print("5 rupees",note5)
print("2 ruppees",note2)
print("1 rupees",note1) 
