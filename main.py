
import hashlib
import os


def hash_file(path):
    sha256_hash = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while chunk := file.read(4096):
                sha256_hash.update(chunk)

        return sha256_hash.hexdigest()

    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")

    except PermissionError:
        print(f"[ERROR] Permission denied: {path}")

    except IsADirectoryError:
        print(f"[ERROR] Expected a file, got a directory: {path}")

    except OSError as error:
        print(f"[ERROR] Could not read {path}: {error}")

    return None


def scan_directory(folder_path):
    try:
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)

            if os.path.isfile(file_path):
                file_hash = hash_file(file_path)

                if file_hash is not None:
                    print(f"File: {filename}")
                    print(f"SHA-256: {file_hash}")
                    print("-" * 60)

    except FileNotFoundError:
        print(f"[ERROR] Directory not found: {folder_path}")

    except PermissionError:
        print(f"[ERROR] Permission denied: {folder_path}")

    except OSError as error:
        print(f"[ERROR] Could not access directory: {error}")


if __name__ == "__main__":
    scan_directory("test_folder")

