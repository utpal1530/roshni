
import json
import os

file_path = r"c:\Users\pubgz\Music\vs projects\messages.json"

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content.replace("Khushi", "Roshini").replace("khushi", "roshini")
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("Successfully replaced Khushi with Roshini in messages.json")
except Exception as e:
    print(f"Error: {e}")
