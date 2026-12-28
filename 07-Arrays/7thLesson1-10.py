test_results = [
   False, True, False, True, True,
   True, True, False, True, True,
   False, True, True, True, False
]
# Number of questions:
# Number of correct answers:
# Number of incorrect answers:
# Percentage of correct answers:
number_of_questions= len(test_results)
number_of_correct_answers=0
number_of_incorrect_answers=0
for results in test_results:
    if results== True:
        number_of_correct_answers= number_of_correct_answers+1
    elif results== False:
        number_of_incorrect_answers=number_of_incorrect_answers +1

percentage_of_correct= (number_of_correct_answers/number_of_questions)*100
print("Number of questions: ",number_of_questions )
print("Number of correct answers: ",number_of_correct_answers )
print("Number of incorrect answers: ", number_of_incorrect_answers )
print(f"Percentage of correct answers: {percentage_of_correct}%")