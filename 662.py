def group_scores(scores):
    grades = {"A": [], "B": [], "C": [], "D": [], "F": []}

    for score in scores:
        if 90 <= score <= 100:
            grades["A"].append(score)
        elif 80 <= score <= 89:
            grades["B"].append(score)
        elif 70 <= score <= 79:
            grades["C"].append(score)
        elif 60 <= score <= 69:
            grades["D"].append(score)
        else:
            grades["F"].append(score)

    return {grade: values for grade, values in grades.items() if values}


scores = list(map(int, input().split()))
print(group_scores(scores))
