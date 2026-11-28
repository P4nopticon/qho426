import os
def cwd():
        path = os.getcwd()
        print(f"The current working directory is {path}")
        print("the directory containt the following files:")
        for file in os.listdir(path):
            print(file)

def run():
    print("Prcoessing...")
    cwd()

run()
