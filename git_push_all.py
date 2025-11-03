#!/usr/bin/python3
import subprocess
from pathlib import Path
from git import Repo

USERNAME="brucelowther"
HOSTNAME="kitfox"
REPO_DIR="projects/gcptraining-221417/repos/"
REPO_REMOTE_DIR="../GitRepo"

# for every directory in REPO_DIR
# make a corresponding directory in REPO_REMOTE_DIR and populate it with git bare.

def list_repo_directories(dir: Path) -> list[str]:
    return [Repo(item) for item in dir.iterdir() if item.is_dir()]


def main():
    cloned_repo_list = list_repo_directories(Path(REPO_DIR))
    assert(len(cloned_repo_list) > 0)
    remote_name = "kitfox"
    for repo in cloned_repo_list:
        print("__________")
        if repo.remote(remote_name).exists():
            print(f"Pushing to remote: {repo}")
            push_info = repo.remote(remote_name).push()
            print(f"Push Info:{push_info}")

        

        
	   
if __name__ == "__main__":
    main()
