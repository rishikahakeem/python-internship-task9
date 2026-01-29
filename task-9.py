import logging
logging.basicConfig(
    filename="error_logs.log",   
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
print("Program started...\n")
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))

    result = a / b    
    print("Result:", result)

    my_list = [10, 20, 30]
    print("Accessing list element:", my_list[5])  
except ZeroDivisionError as e:
    print(" Error: You cannot divide by zero.")
    logging.error("ZeroDivisionError occurred", exc_info=True)
except ValueError as e:
    print("Error: Please enter valid integers only.")
    logging.error("ValueError occurred", exc_info=True)
except IndexError as e:
    print(" Error: List index out of range.")
    logging.error("IndexError occurred", exc_info=True)

except Exception as e:
    print("Unexpected error occurred.")
    logging.error("Unknown error occurred", exc_info=True)
else:
    print(" Program executed successfully without errors.")

finally:
    print("\nProgram execution completed.")
