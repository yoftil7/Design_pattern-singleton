from logger import Logger


def main():
    logger1 = Logger()
    logger2 = Logger()

    logger1.log("Alice logged in.")
    logger2.log("Bob deposited $200.")
    logger1.log("Charlie withdrew $50.")

    print("All Logs:", logger1.show_logs())
    print("Logger objects are same:", logger1 is logger2)


if __name__ == "__main__":
    main()
