import os

# Ensure "test.txt" exists before running this
if os.path.exists("test.txt"):
    os.remove("test.txt")
    print("File deleted")
