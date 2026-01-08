import os

def count_items(path="."):
    files = 0
    folders = 0

    for item in os.listdir(path):
        if os.path.isfile(os.path.join(path, item)):
            files += 1
        elif os.path.isdir(os.path.join(path, item)):
            folders += 1

    return files, folders


if __name__ == "__main__":
    file_count, folder_count = count_items()
    print("Files:", file_count)
    print("Folders:", folder_count)