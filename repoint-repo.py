#!/usr/bin/python3
import subprocess
from pathlib import Path
from git import Repo

USERNAME="brucelowther"
HOSTNAME="kitfox"
REPO_DIR="projects/gcptraining-221417/repos/"
REPO_REMOTE_DIR="GitRepo"

def git_remove_remote(dir: Path, dryrun = True):
    command = 'git remote remove orign'
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=True)
        output_lines = result.stdout.splitlines()
        for line in output_lines:
            print(f"result:{line}")
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {e}")
        print(f"stderr: {e.stderr}")
    except Exception as e:
        print(f"unexpected error:{e}")


def git_define_remote(dir: Path, repo_name: str, dryrun = True):
    command = f'git remote add orign {USERNAME}@{HOSTNAME}:GitRepo/{repo_name}'
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=True)
        output_lines = result.stdout.splitlines()
        for line in output_lines:
            line = Path(line)
            print(f"result:{line}")
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {e}")
        print(f"stderr: {e.stderr}")
    except Exception as e:
        print(f"unexpected error:{e}")
    

def list_repo_directories(dir: Path) -> list[str]:
    return [Repo(item) for item in dir.iterdir() if item.is_dir()]

def main():
    repo_list = list_repo_directories(Path(REPO_DIR))
    assert(len(repo_list) > 0)
    for repo in repo_list:
        print("__________")
        repo_short_name = Path(repo.working_dir).name
        original_remote_name = 'origin'
        original_remote_url = repo.remote(original_remote_name).url
        print(f"{repo_short_name}: {original_remote_name}:{original_remote_url}")
        #adding new remote:
        new_remote_name = 'kitfox'
        new_remote_path = f"{USERNAME}@{HOSTNAME}:{REPO_REMOTE_DIR}/{repo_short_name}.git"
        print(f"Adding remote: {new_remote_name=}: {new_remote_path=}")
        #if it exists then remove the create.
        if repo.remote(new_remote_name).exists():
            print(f"remote already exists.. removing then create. ...{new_remote_name}")
            repo.delete_remote(repo.remote(new_remote_name))
        repo.create_remote(new_remote_name, new_remote_path)

        
	   
if __name__ == "__main__":
    main()
