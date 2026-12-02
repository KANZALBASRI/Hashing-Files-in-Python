from main import hash_file, scan_directory

print("\n=== Testing missing file ===")
result = hash_file("test_folder/missing.txt")
print("Result:", result)

print("\n=== Testing missing directory ===")
scan_directory("unknown_folder")
