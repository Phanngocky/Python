# lab 4 - exrcise 4

# school results

scores = input("enter your quarter scores: ")
scores = scores.split(" ")
score = (float(scores[0]) + float(scores[1]) + float(scores[2]))/3
print("your final score is {0:0.2f}".format(score))
print("rating:",end=" ")

if score < 7:
    print("very poor")
elif score < 10:
    print("poor")
elif score < 13:
    print("fair")
elif score < 16:
    print("good")
elif score < 19:
    print("very good")
else:
    print("outstanding")
