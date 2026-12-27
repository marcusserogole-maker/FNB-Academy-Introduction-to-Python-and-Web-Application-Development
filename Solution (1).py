import json
import os


def saveJsonFile():
    # try/except/finally to handle saving a JSON file safely
    try:
        with open('newZooAnimals.json', 'w') as NZA:
            toStore = [
                {
                    "name": "bob",
                    "age": 20,
                    "species": "crocodile"
                },
                {
                    "name": "susan",
                    "age": 10,
                    "species": "pigeon"
                }
            ]
            json.dump(toStore, NZA)
        print("JSON file saved successfully!")

    except FileNotFoundError as Fnf:
        print(f"Could not find file {Fnf.filename}")

    finally:
        # finally always runs, whether there was an error or not
        print("Finished trying to save JSON file.")


def saveTextFile(multiple, valueArray, value2):
    # TODO 1 (done): multiply 'multiple' by each value in valueArray,
    # keep a running total, then divide by value2 at the end

    result = multiple

    for v in valueArray:
        result *=v

    # try/except to catch a divide-by-zero error
    try:
        result = result / value2

        # Check if the file already exists so we don't overwrite old data.
        # If it exists, we will use "a" (append) mode instead of "w" (write) mode.
        if os.path.exists("output.txt"):
            mode = "a"
        else:
            mode = "w"

        with open("output.txt", mode) as file:
            file.write(f"Multiple used: {multiple}\n")
            file.write(f"Values: {valueArray}\n")
            file.write(f"Final result: {result}\n")

        print("Text file saved successfully!")

    except ZeroDivisionError:
        print("Oops! You can't divide by 0. Please choose a different value2.")


def readTextFile(filename):
    try:
        with open(filename, "r") as file:
            contents = file.readlines()

        print("---- File Contents ----")
        for line in contents:
            # .strip() removes the extra newline character at the end
            print(line.strip())
        print("------------------------")

    except FileNotFoundError:
        print(f"Sorry, the file '{filename}' could not be found.")


def demo():
    saveJsonFile()

    # NOTE: passing 0 as value2 here will trigger the ZeroDivisionError message
    saveTextFile(5, [1, 3, 5, 7], 0)

    # Try again with a valid value2 so something actually gets saved
    saveTextFile(5, [1, 3, 5, 7], 2)

    # NOTE you may replace this file name with any file name of your choosing
    readTextFile("output.txt")

demo()