"my_git_helper_automation"

import subprocess

print("Checking changed files...")
subprocess.run(["git","status", "-s"])

branch_name = input("New branch name : ")
commit_message = input("Commit message : ")
confirm = input("Are you willing to proceed? (y/n)").lower()


if branch_name == "" or commit_message == "":
    print("Erroree")
elif confirm == "y": 
    print("Starting git push to",branch_name)
    subprocess.run(["git","add", "."])
    subprocess.run(["git","checkout", branch_name])
    subprocess.run(["git","commit","-m",commit_message])
    subprocess.run(["git","push","-u","origin", branch_name])
    print("Pushed to", branch_name)
else:
    print("Cancelled")

