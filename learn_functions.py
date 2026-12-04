# def clock(time):
#     print(f"It is {time} on clock")

# clock("05:15pm")
# clock("01:00am")







def check_length(password, min_length):
    if len(password) >= min_length:
        return True
    else:
        return False

result = check_length("rand0mP@ss", 7)
print(result) # True








# def score_password(password, score_list):
    
#     score = 0

#     if len(password) >= 7:
#         score += 1
#     elif len(password) >= 13:
#         score += 1
#     elif any(c.isdigit() for c in password):
#         score += 1
#     elif any(c.isupper() for c in password):
#         score += 1
#     elif password not in score_list:
#         score_list += 1

#     return score_list







# # Scope prevents functions from accidentally interfering with each other's data. It is a feature, not a limitation.

# def calc():
#     result = 33  # local variable, only existing and accessible for inside the function (scope)
#     return result

# calc()
# print(result)  # 'result' is not defined here (outside the function. Will cause an error
