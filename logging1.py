#===================python logging levels====================================

# import logging
# logging.basicConfig(filename="newfile.txt", level=logging.DEBUG)
# logging.debug("this indicates the debugging information")
# logging.info("this indicates the important information")
# logging.error("this indicates the error information")
# logging.warning("this indicates the warning information")
# logging.critical("this indicates the critical information")








import logging

# Configure logging
logging.basicConfig(
    filename="newfile.txt",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    a = int(input("Enter first integer number: "))
    b = int(input("Enter second integer number: "))
    print(a / b)

except (ZeroDivisionError, ValueError) as message:
    print("Error:", message)
    logging.exception("An exception occurred")

print("Logging level is set up. Check 'newfile.txt' for log details.")
