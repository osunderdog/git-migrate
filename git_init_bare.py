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
    for repo in cloned_repo_list:
        print("__________")
        repo_short_name = Path(repo.working_dir).name
        bare_repo_path = Path(REPO_REMOTE_DIR) / f"{repo_short_name}.git"
        print(f"Barerepo:{bare_repo_path} exists?:{bare_repo_path.exists()}")
        if not bare_repo_path.exists():
            print(f"Creating directory for bare repo {bare_repo_path}")
            bare_repo_path.mkdir(parents=False, exist_ok=True)
            print(f"Initializing bare repo {bare_repo_path}...")
            bare_repo = Repo.init(bare_repo_path, bare=True)
            print(bare_repo)
        

        
	   
if __name__ == "__main__":
    main()
