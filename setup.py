import os, io
## Create all files.

## Exercise folder
## Program files
## Input files


def main():
    for i in range(1,12):
        dayName = "day"+str(i)
        inputFolder = "calendar/"+dayName+"/input"
        inputNameEasy = "input.in"
        inputNameHard = "inputhard.in"
        programFolder = "calendar/"+dayName+"/code"
        try:
            os.makedirs(inputFolder)
            os.makedirs(programFolder)
            io.open("./"+inputFolder+"/"+inputNameEasy,'w')
            io.open("./"+inputFolder+"/"+inputNameHard,'w')
            print(f"Directory '{dayName}' created successfully.")
        except FileExistsError:
            print(f"Directory '{dayName}' already exists.")
        except PermissionError:
            print(f"Permission denied: Unable to create '{dayName}'.")
        except Exception as e:
            print(f"An error occurred: {e}")


main()
