import sys

def quiz_bee(): 
    # Register - Ask for user name
    user_name = input("Please enter your name to register: ").strip()
    if not user_name:
        print("You must enter a name to register. Exiting quiz.")
        return
    
    # Start the QuizBEE
    while True:
        quizbee = input(f"Hello, {user_name}! Are you ready for the quizbee? (yes/no/exit): ").strip().lower()
        if quizbee == 'no' or quizbee == 'exit':
            print("Thank you! See you next time.")
            break
        elif quizbee == 'yes': 
          
            # Initialize score at the start of the quiz
            score = 0
            print("level 1 Easy questions")
            
            print("Please answer the following questions:")

           #level 1 Easy questions
            question1 = input("1. What is used to stop a loop early?").strip().lower()
            if question1 == 'break':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is break.")
            
            question2 = input("2. What function converts a string into an integer? ").strip().lower()
            if question2 == 'int':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is int. ")
            
            question3 = input("3. Which function is used to find the length of a string or list?").strip().lower()
            if question3 == 'len':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is len.")
            
            question4 = input("4. What data type is the value like 123? ").strip().lower()
            if question4 == 'string':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is string.")
            
            question5 = input("5. What keyword is used to define a function in python?").strip().lower()
            if question5 == 'def':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is def.")

            
        quizbee = input("Do you want to proceed to level 2 Medium questions? (yes/no/exit): ").strip().lower()
        if quizbee == 'no' or quizbee == 'exit':
            print("Thank you! for taking the quiz.")
            sys.exit()
        elif quizbee == 'yes':

            print("level 2 Medium questions")
            #level 2 Medium questions

            question6 = input("6. What method is used to add an element to the end of a list in python? ").strip().lower()
            if question6 == 'append':
                print("Correct! well done.")
                score +=1   
            else:
                print("Incorrect. The correct answer is append.")
            
            question7 = input("7. What is the keyword to handle exceptions in Python? ").strip().lower()
            if question7 == 'try':
                print("Correct! well done.")
                score +=1
            else:
               print("Incorrect. The correct answer is try.")

            question8 = input("8.How do you check if a number is greater than 10 and print 'Big'or 'Small' accordingly? ").strip().lower()
            if question8 == 'if' or 'else':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is if and else.")
           
            question9 = input("9. Which built-in function is used to get user input in Python? ").strip().lower()
            if question9 == 'input':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is input.")
            
            question10 = input("10. How do you ask the user for their name and print a greeting?").strip().lower()
            if question10 == 'input'or 'print': 
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is input and print.")


        quizbee = input("Do you want to proceed to level 2 Medium questions? (yes/no/exit): ").strip().lower()
        if quizbee == 'no' or quizbee == 'exit':
            print("Thank you! for taking the quiz.")
            sys.exit()
        elif quizbee == 'yes':

            print("level 3 Hard questions")
            #level 3 Hard questions
          
            question11 = input("11. What causes a syntax error? ").strip().lower()
            if question11 == 'missing colon':
                print("Correct! well done.")
                score +=1   
            else:
                print("Incorrect. The correct answer is missing colon.")
        
            question12 = input("12. What marks a comment in Python? ").strip().lower()
            if question12 == '# symbol':  
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is # symbol.")

            question13 = input("13. Which method is used to define string representation of an object? ").strip().lower()
            if question13 == 'str':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is str.")
            
            question14 = input("14.  Which of the following is NOT a valid Python data type? ").strip().lower()
            if question14 == 'map':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is map.") 
            
            question15 = input("15. What is the purpose of the 'with' statement in Python? ").strip().lower()
            if question15 == 'resource management':
                print("Correct! well done.")
                score +=1
            else:
                print("Incorrect. The correct answer is resource management.")
    
            
            # Display the score after all questions
            print(f"{user_name}, your total score is: {score} out of 10")

            again = input("Do you want to quiz again (yes/no/exit): ").strip().lower()
            if again == 'no' or again == 'exit':
                print("Better luck next time, thank you for taking this quiz!")
                break
        else:
            print("Invalid input. Please type 'yes', 'no', or 'exit'.")

quiz_bee()