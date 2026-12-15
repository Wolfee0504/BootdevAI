#
#
# Get File Content
# Now that we have a function that can get the contents of a directory, we need one that can get the contents of a file. 
# Again, we'll just return the file contents as a string, or an error string if something went wrong.
#
# As always, we'll scope the function to a specific working directory, which will be set by us, not by the LLM agent.
# 
from functions.get_file_content import get_file_content

def main():
    content= get_file_content("calculator", "lorem.txt")
    print(len(content))
    print(f"lorem.txt truncated: {'truncated' in content}")
    #print(content)

    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

main()
