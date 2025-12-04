import os
import random
import subprocess
from datetime import datetime, timedelta

def get_positive_int(prompt, default=20):
    while True:
        try:
            user_input = input(f"{prompt} (default {default}): ")
            if not user_input.strip():
                return default
            value = int(user_input)
            if value > 0:
                return value
            else:
                print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

def get_repo_path(prompt, default="."):
    while True:
        user_input = input(f"{prompt} (default current directory): ")
        if not user_input.strip():
            return default
        if os.path.isdir(user_input):
            return user_input
        else:
            print("Directory does not exist. Please enter a valid path.")

def get_filename(prompt, default="data.txt"):
    user_input = input(f"{prompt} (default {default}): ")
    if not user_input.strip():
        return default
    return user_input

def make_commit(date, repo_path, filename, message="graph-greener!"):
    filepath = os.path.join(repo_path, filename)
    with open(filepath, "a") as f:
        f.write(f"Commit at {date.isoformat()}\n")
    subprocess.run(["git", "add", filename], cwd=repo_path)
    env = os.environ.copy()
    date_str = date.strftime("%Y-%m-%dT%H:%M:%S")
    env["GIT_AUTHOR_DATE"] = date_str
    env["GIT_COMMITTER_DATE"] = date_str
    subprocess.run(["git", "commit", "-m", message], cwd=repo_path, env=env)

def main():
    print("="*60)
    print("🌱 Welcome to graph-greener - GitHub Contribution Graph Commit Generator 🌱")
    print("="*60)
    print("This tool will fill your contribution graph with commits across multiple years.\n")

    years = get_positive_int("How many past years do you want to green up", 2)
    repo_path = get_repo_path("Enter the path to your local git repository", ".")
    filename = get_filename("Enter the filename to modify for commits", "data.txt")

    today = datetime.now()
    total_commits = 0

    for y in range(years):
        print(f"\n📅 Year {-y} (from today):")
        start_date = today - timedelta(days=365 * (y + 1))
        unique_days = random.sample(range(0, 365), 120)  # 120 unique days in that year

        for day_offset in unique_days:
            base_day = start_date + timedelta(days=day_offset)

            # Some days are greener
            if random.random() < 0.7:
                commits_today = random.randint(1, 3)
            else:
                commits_today = random.randint(5, 10)

            for c in range(commits_today):
                time_offset = timedelta(minutes=random.randint(0, 720))
                commit_time = base_day + time_offset
                print(f"[{total_commits + 1}] Commit at {commit_time.strftime('%Y-%m-%d %H:%M:%S')}")
                make_commit(commit_time, repo_path, filename)
                total_commits += 1

    print(f"\n🌿 Total commits made: {total_commits}")
    print("\n🚀 Pushing commits to your remote repository...")
    subprocess.run(["git", "push", "--force"], cwd=repo_path)
    print("✅ All done! Check your GitHub contribution graph in a few minutes.\n")
    print("💡 Tip: Use a separate repo for this if you don’t want to mess with real projects.")

if __name__ == "__main__":
    main()
