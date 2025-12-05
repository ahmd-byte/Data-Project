import os
import shutil
from pathlib import Path
import sys
import datetime

# Autonomous Automation Scripting: Daily Ops Suite

def organize_downloads(downloads_path):
    """Organizes files in the Downloads folder by extension."""
    print(f"Organizing {downloads_path}...")
    path = Path(downloads_path)
    if not path.exists():
        print("Path does not exist.")
        return

    extensions = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
        'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
        'Archives': ['.zip', '.rar', '.tar', '.gz'],
        'Installers': ['.exe', '.msi', '.dmg', '.iso'],
        'Code': ['.py', '.js', '.html', '.css', '.json']
    }

    for file in path.iterdir():
        if file.is_file() and not file.name.startswith('.'):
            moved = False
            for category, exts in extensions.items():
                if file.suffix.lower() in exts:
                    dest_dir = path / category
                    dest_dir.mkdir(exist_ok=True)
                    try:
                        shutil.move(str(file), str(dest_dir / file.name))
                        print(f"Moved {file.name} -> {category}/")
                        moved = True
                        break
                    except Exception as e:
                        print(f"Error moving {file.name}: {e}")
            
            if not moved:
                # Move 'Other' files
                dest_dir = path / 'Others'
                dest_dir.mkdir(exist_ok=True)
                shutil.move(str(file), str(dest_dir / file.name))

def create_daily_log():
    """Creates a markdown file for today's notes."""
    today = datetime.date.today().isoformat()
    filename = f"Log_{today}.md"
    
    if not os.path.exists(filename):
        with open(filename, 'w') as f:
            f.write(f"# Daily Log: {today}\n\n## Goals\n- [ ] \n\n## Notes\n")
        print(f"Created {filename}")
    else:
        print(f"{filename} already exists.")

if __name__ == "__main__":
    print("--- Antigravity Automation Suite ---")
    print("1. Organize Downloads")
    print("2. Create Daily Log")
    
    choice = input("Select task (1-2): ")
    
    if choice == '1':
        path = input("Enter path to Downloads folder: ")
        organize_downloads(path)
    elif choice == '2':
        create_daily_log()
    else:
        print("Invalid choice.")
