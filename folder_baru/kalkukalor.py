angka1 = int(input("Masukkan angka 1 : "))
angka2 = int(input("Masukkan angka 2 : "))
operasi = input("Masukkan pilihan(+-*/) : ")

if operasi == "+":
    print(f"{angka1} + {angka2} = {angka1+angka2}")
elif operasi == "-":
    print(f"{angka1} - {angka2} = {angka1-angka2}")    
elif operasi == "*":
    print(f"{angka1} * {angka2} = {angka1*angka2}") 
elif operasi == "/":
    print(f"{angka1} / {angka2} = {angka1/angka2}")  
else:
    print("Masukkan sesuai pilihan")     