import os

def symlinks(path: str):
    broken_links = []
    for root, dirs, files in os.walk(path):
        for name in files + dirs:
            full_path = os.path.join(root, name)
            if os.path.islink(full_path):
                target = os.readlink(full_path)
                if not os.path.exists(full_path):
                    broken_links.append(full_path)
                    print(f"broken link: {full_path} to {target}")
    return(broken_links)

print("Enter path: ")
a = input()
symlinks(a)

# "C:/Users/viper/Desktop"