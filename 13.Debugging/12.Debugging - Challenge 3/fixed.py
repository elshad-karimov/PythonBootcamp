# Debugging - Challenge 3 (Score Checker) - fixed
# 1) SyntaxError: float( was never closed
# 2) NameError: D must be the string "D"
# 3) Logical error: several grades printed, use if / elif / else
input_score = input("Enter score: ")
score = float(input_score)


if score >= 0.0 and score <= 1.0:
    if score >= 0.9:
        print("A")
    elif score >= 0.8:
        print("B")
    elif score >= 0.7:
        print("C")
    elif score >= 0.6:
        print("D")
    else:
        print("F")
else:
    print("Bad score")
