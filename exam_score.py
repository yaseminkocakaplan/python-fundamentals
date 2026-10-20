exam_score = int(input("Please enter your exam score: "))

if exam_score >= 85:
    print("Grade:A (Excellent)")
elif exam_score >= 70 and exam_score <= 84:
    print("Grade:B (Good)")
elif exam_score >=50 and exam_score <= 69:
    print("Grade:C (Avarage)")
else:
    print("Grade:F (Failed)")
