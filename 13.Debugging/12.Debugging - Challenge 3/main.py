# Debugging - Challenge 3 (Score Checker)
input_score = input("Enter score: ")
score = float(input_score


if score >= 0.0 and score <= 1.0:
    if score >= 0.9:
        print("A")
    if score >= 0.8:
        print("B")
    if score >= 0.7:
        print("C")
    if score >= 0.6:
        print(D)
    else:
        print("F")
else:
    print("Bad score")
