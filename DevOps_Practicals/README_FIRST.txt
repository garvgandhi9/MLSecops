DEVOPS / MLOPS PRACTICALS - 20 EXPERIMENTS
==========================================

Every experiment has its own folder. Inside each folder:
  - the code / dataset
  - steps.txt  -> the exact commands to type, in order

DATASETS: every dataset is a SMALL CSV (10-20 rows) you can type yourself.
The exact rows are written in STEP 0 of each steps.txt.

APPLICATION UI: every folder has ui.py - a simple window app (Tkinter, built into
Python, nothing to install). Run it with:  python ui.py

HOW TO USE IN THE EXAM
  1. VS Code -> File -> Open Folder -> pick the experiment folder (e.g. exp11_heatwave_model)
  2. Terminal -> New Terminal
  3. Follow steps.txt from top to bottom


ONE-TIME SETUP (do this tonight)
--------------------------------
1. Python 3.12   -> https://www.python.org/downloads/
   IMPORTANT: on the first install screen tick "Add python.exe to PATH".

2. Git           -> https://git-scm.com/download/win  (keep all default options)

3. VS Code       -> install the "Python" extension (by Microsoft)

4. Open this main folder in VS Code, open a terminal and run:
       pip install -r requirements_all.txt

5. Tell Git who you are (once):
       git config --global user.name "Misha Parekh"
       git config --global user.email "your-github-email@example.com"

6. Docker Desktop -> open it and wait for "Engine running" before exps 13, 14, 18.

7. Check everything:
       python --version
       git --version
       docker --version
       dvc --version


EXPERIMENT LIST
---------------
 1  exp01_heatwave_git            Git repo + Python + README, push to GitHub
 2  exp02_sugarcane_github        Dataset description + source, commit, push
 3  exp03_satellite_versioning    Modify file, two commits, view history
 4  exp04_battery_branch          Branch model-development, edit README, merge
 5  exp05_urine_clone             Clone repo, add file, push
 6  exp06_heatwave_preprocessing  Missing values + normalization
 7  exp07_sugarcane_preprocessing Duplicates, missing values, feature selection
 8  exp08_satellite_preprocessing Cleaning, feature selection, normalization
 9  exp09_urine_preprocessing     Missing values, encoding, classification prep
10  exp10_battery_dvc             Cleaning + dataset versioning with DVC
11  exp11_heatwave_model          Decision Tree + evaluation metrics
12  exp12_sugarcane_model         Decision Tree classifier + accuracy
13  exp13_docker_heatwave         Dockerfile, build, run
14  exp14_docker_satellite        Docker image, run, verify
15  exp15_actions_heatwave        GitHub Actions - run program on push
16  exp16_ci_sugarcane            CI - install deps + run test file
17  exp17_ci_battery              CI - install libs + model evaluation tests
18  exp18_trivy_satellite         Trivy security scan of Docker image
19  exp19_api_key_heatwave        API key access control (Flask)
20  exp20_drift_detection         Data drift detection (KS test)


COMMON PROBLEMS
---------------
"python is not recognized"      -> use  py  instead of  python  (e.g. py model.py)
"pip is not recognized"         -> use  python -m pip install ...
"dvc is not recognized"         -> use  python -m dvc ...
"remote origin already exists"  -> git remote remove origin   then add again
Push asks for login             -> a browser window opens, sign in to GitHub
"Author identity unknown"       -> do setup step 5
Need to redo a git experiment   -> Remove-Item -Recurse -Force .git   then start again
Docker "cannot connect / pipe"  -> Docker Desktop is not running; open it and wait
"src refspec main does not match" -> you have not committed yet; do git commit first
For exps 1, 2, 15, 16, 17 create the GitHub repo EMPTY (no README).
Replace YOUR-USERNAME in the URLs with your GitHub username.
