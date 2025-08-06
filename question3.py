#Grade Average Calculator

def calculate_average(scores):
    return sum(scores) / len(scores)

def get_letter_grade(Average):
    if Average >= 90:
        return "A"
    
    elif Average >= 80:
        return "B"
    elif Average >= 70:
        return "C"
    elif Average >= 60:
        return "D"
    else:
        return "F"
    
def main():
    scores = []
    count = int(input("How many test scores do you want to enter? "))
       
    i = 1
    while len(scores) < count:
        score = float(input(f"Enter score {i}: "))
        scores.append(score)
        i += 1
           
    avg = calculate_average(scores)
    grade = get_letter_grade(avg) 
    
    print("\n=== Grade report ===")
    print(f"Test scores: {scores}")
    print(f"Average scores: {avg:.2f}")
    print(f"Letter grade: {grade}")
main()    