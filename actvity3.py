print("Enter marks obtained in 4 subjects:")
maths =int(input("Maths : "))
english =int(input("English : "))
science =int(input("Science : "))
bangla =int(input("Bangla : "))

sum = maths+english+science+bangla
print("The sum of matths, english,science and bangla:", sum)

perc = (sum/400)*100

print(end="percentage mark = ")
print(perc)