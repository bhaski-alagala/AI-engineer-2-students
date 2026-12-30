from tinyai import TinyAI
from projects import PROJECTS, run

for n, (name, _) in PROJECTS.items():
    print(n, name)
number = input("Project: ").strip()
print("Type your text. Finish with an empty line.")
lines = []
while line := input():
    lines.append(line)
try:
    print(run(number, "\n".join(lines), TinyAI()))
except ValueError as e:
    print(e)
