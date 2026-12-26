"my_git_helper_automation"

import subprocess

""" Previous : This works only for creating new branch and commit

print("Checking changed files...")
subprocess.run(["git","status", "-s"])

branch_name = input("New branch name : ")
commit_message = input("Commit message : ")
confirm = input("Are you willing to proceed? (y/n)").lower()


if branch_name == "" or commit_message == "":
    print("Error: Branch name and commit message cannot be empty.")
elif confirm == "y": 
    print("Starting git push to",branch_name)
    subprocess.run(["git","checkout","-b", branch_name])
    subprocess.run(["git","add", "."])
    subprocess.run(["git","commit","-m",commit_message])
    subprocess.run(["git","push","-u","origin", branch_name])
    print("Pushed to", branch_name)
else:
    print("Cancelled")

"""

print("Checking changed files...")
subprocess.run(["git","status", "-s"])

branch_mode = int(input("1 = Existing branch, 2 = New branch : "))


if branch_mode == 1:
    branch_name = input("branch name : ")
    commit_message = input("Commit message : ")
    confirm = input("Are you willing to proceed? (y/n): ").lower()
    if branch_name == "" or commit_message == "":
        print("Error: Branch name and commit message cannot be empty.")
    elif confirm == "y": 
        print("Starting git push to",branch_name)
        subprocess.run(["git","checkout", branch_name])
        subprocess.run(["git","add", "."])
        subprocess.run(["git","commit","-m",commit_message])
        subprocess.run(["git","push","-u","origin", branch_name])
        print("Pushed to", branch_name)
    else:
        print("Cancelled")
elif branch_mode == 2:
    branch_name = input("branch name : ")
    commit_message = input("Commit message : ")
    confirm = input("Are you willing to proceed? (y/n): ").lower()
    if branch_name == "" or commit_message == "":
        print("Error: Branch name and commit message cannot be empty.")
    elif confirm == "y": 
        print("Starting git push to",branch_name)
        subprocess.run(["git","checkout","-b", branch_name])
        subprocess.run(["git","add", "."])
        subprocess.run(["git","commit","-m",commit_message])
        subprocess.run(["git","push","-u","origin", branch_name])
        print("Pushed to", branch_name)
    else:
        print("Cancelled")
else:
    print("Cancelled")



