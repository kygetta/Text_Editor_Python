# Objective: Methods to Open, Read, Write, Close, etc. a file

class io:
    def __init__(self):
        self.title = input("Text Title...\n")
        self.content = input("Type freely... ('quit' to exit)\n")
        self.auto_save = True # default setting

    def input(self):
        print(f"Title: {self.title}")
        print(f"content: {self.content}")
        temp = input("Type freely...")
        try:
            with open('text.txt', 'w') as text:
                text.write(temp)
        except Exception as e:
            print("There is a problem", str(e))

if __name__ == "__main__":
    # Instance of io
    file = io()
    # Display
    file.input()
