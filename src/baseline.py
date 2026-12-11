import os 
import argparse

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Find duplicate files in a directory"
    )

    parser.add_argument(
        "directory",
        help="Directory to search for duplicate files"
    )

    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        parser.error("The specified path is not a valid directory")

    return args

def find_files(directory):
    files = []

    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            files.append(file_path)

    return files

def files_are_equal(file1, file2):
    with open(file1, "rb") as f1:
        content1 = f1.read()

    with open(file2, "rb") as f2:
        content2 = f2.read()

    return content1 == content2

def find_duplicates(files):
    duplicates = []
    checked_files = set()

    for i in range(len(files)):
        if files[i] in checked_files:
            continue

        group = [files[i]]

        for j in range (i+1, len(files)):
            if files[j] in checked_files:
                continue

            if files_are_equal(files[i], files[j]):
                group.append(files[j])
                checked_files.add(files[j])

        if len(group)> 1:
            duplicates.append(group)

        checked_files.add(files[i])

    return duplicates

if __name__ == "__main__":
    args = parse_arguments()
    directory = args.directory

    files = find_files(directory)
    duplicates = find_duplicates(files)

    print(f"Found {len(files)} files")
    print(f"Found {len(duplicates)} duplicate groups:")

    for group in duplicates:
        print("Duplicate group:")
        for file in group:
            print(file)