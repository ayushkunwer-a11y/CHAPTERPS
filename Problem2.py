import os

directory_path = '/'  # Current directory

content = os.listdir(directory_path)

for item in content:
    print(item)