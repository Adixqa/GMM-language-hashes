import os
import hashlib

def CalculateSHA256(filepath):
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def ProcessDirectory(directory):
    entries = os.listdir(directory)

    for filename in entries:
        filepath = os.path.join(directory, filename)

        if os.path.isdir(filepath):
            ProcessDirectory(filepath)

    for filename in entries:
        if not filename.endswith(".csv"):
            continue

        filepath = os.path.join(directory, filename)

        checksum = CalculateSHA256(filepath)

        output_path = filepath[:-4]

        with open(output_path, "w") as output:
            output.write(checksum)

        os.remove(filepath)
        print(f"Processed: {filepath}")

    for filename in os.listdir(directory):
        if filename.endswith(".meta"):
            filepath = os.path.join(directory, filename)
            os.remove(filepath)
            print(f"Deleted: {filepath}")


if __name__ == "__main__":
    ProcessDirectory(os.getcwd())
    print("Done!")