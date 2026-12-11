import os 
import argparse
import hashlib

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

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()

def get_file_size(file_path):
    return os.path.getsize(file_path)

def files_are_equal(file1, file2):
    with open(file1, "rb") as f1:
        content1 = f1.read()

    with open(file2, "rb") as f2:
        content2 = f2.read()

    return content1 == content2

def group_files_by_size(files):
    groups = {}

    for file_path in files:
        size = get_file_size(file_path)

        if size not in groups:
            groups[size] = []

        groups[size].append(file_path)

    return groups

def find_duplicates(files):
    size_groups = group_files_by_size(files)

    duplicates = []

    for group in size_groups.values():
        if len(group) < 2:
            continue

        hash_groups = {}

        for file_path in group:
            file_hash = calculate_hash(file_path)

            if file_hash not in hash_groups:
                hash_groups[file_hash] = []

            hash_groups[file_hash].append(file_path)

        for hash_group in hash_groups.values():
            if len(hash_group) < 2:
                continue

            reference_file = hash_group[0]
            duplicate_group = [reference_file]

            for file_path in hash_group[1:]:
                if files_are_equal(reference_file, file_path):
                    duplicate_group.append(file_path)

            if len(duplicate_group) > 1:
                duplicates.append(duplicate_group)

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