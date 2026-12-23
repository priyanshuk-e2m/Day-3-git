print("Hello World!")

def read_pdf(filename: str):
    with open(filename, "r") as f:
        content = f.read()

    return content

# This will cause a merge conflict

#I didn't pull main before pushing