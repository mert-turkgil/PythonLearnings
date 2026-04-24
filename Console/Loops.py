fruits = ["Apples","Pear"]
for fruit in fruits:
 print(fruit)
 print(fruit+ " pie") 

max_score = 0
student_scores = [5,10,25,155,200,100,50,15,1,0,25,65,95,75,74,73,72,71,70,99]
for score in student_scores:
    if score > max_score:
        max_score = score
        print(max_score)

# total=0
# for number in range(1,101):
#     print(number)
#     total += number
#     print(total)

for number in range(1,101):
    if number%5==0 and number%3==0:
        print("FizzBuzz")
    elif number%5==0:
        print("Buzz")
    elif number%3==0:
        print("fizz")
    else:
        print(number)
print("------------------------------")