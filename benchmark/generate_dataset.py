import os
import random
import shutil

def generate_dataset(directory, base_files=1000, duplicate_percentage=77):
    if os.path.exists(directory):
        shutil.rmtree(directory)

    os.makedirs(directory)

    random.seed(42)

    duplicate_files = int(base_files * duplicate_percentage / 100)

    original_files = []

    for i in range(base_files):
        file_path = os.path.join(directory, f"file_{i}.txt")

        content = f"Unique content for file {i}"

        with open(file_path, "w") as file:
            file.write(content)

        original_files.append(file_path)

    duplicate_sources = random.sample(original_files, duplicate_files)

    for i, source in enumerate(duplicate_sources):
        destination = os.path.join(directory, f"duplicate_{i}.txt")
        shutil.copy2(source, destination)

if __name__ == "__main__":
    generate_dataset("benchmark/dataset")

    print("Dataset generation completed!")