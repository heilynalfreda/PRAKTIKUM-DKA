celcius = int(input("Masukkan suhu Celcius: ")) #input suhu dalam Celcius dan simpan di variabel celcius
Fahrenheit = (celcius * 9/5) + 32 #nilai fahrenheit = nilai celcius * 9/5 + 32
Kelvin = celcius + 273.15 #nilai kelvin = nilai celcius + 273.15

print("{:.1f} C = {:.2f} F = {:.2f} K".format(celcius, Fahrenheit, Kelvin))