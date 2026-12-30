import subprocess

local_path = r"C:\Users\Lyath\OneDrive\Desktop\Lyathc@saerosoft\Python_"

mode = input("Do you want to pull request? [y/n]: ").lower()

if mode == "y":
    branch_name = input("Enter your branch name: ").strip()                           
    if branch_name == "":
        print("Branch name empty, run again!")
    else:
        subprocess.run(["git","pull", "origin", branch_name], cwd = local_path)         #cwd = repo path
else:     
    print("Cancelled")


