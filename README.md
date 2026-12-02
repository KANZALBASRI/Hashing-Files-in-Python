# FileWatch – File Integrity Monitor

A lightweight Python-based file integrity monitoring tool that calculates SHA-256 hashes to identify changes in files.

## 1. Project Overview

FileWatch is a beginner cybersecurity project developed to demonstrate how cryptographic hashing can be used for file integrity verification.

The tool scans a specified test directory, calculates the SHA-256 hash of each file, and displays the results.

It also demonstrates the avalanche effect: even a small modification to a file produces a significantly different hash.

## 2. Features

- Calculate SHA-256 hashes of files.
- Read files in binary mode.
- Process files in 4096-byte chunks.
- Scan multiple files inside a directory.
- Handle missing and inaccessible files.
- Demonstrate file integrity verification.

## 3. Technologies Used

- Python 3
- hashlib
- os

## 4. Project Structure

```text
FileWatch/
├── main.py
├── README.md
└── test_folder/
    ├── file1.txt
    ├── file2.txt
    ├── file3.txt
    ├── file4.txt
    └── file5.txt
```

## 5. Requirements

- Python 3.8 or later
- Linux, Windows, or macOS

No external Python packages are required.

## 6. Usage

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project:

```bash
cd FileWatch
```

Run the program:

```bash
python3 main.py
```

The program calculates and displays the SHA-256 hash of each file in the test directory.

## 7. Testing File Integrity

To demonstrate the avalanche effect:

1. Run the script and record the original hash.
2. Modify one character in a test file.
3. Run the script again.
4. Compare the two hashes.

A modified file should produce a different SHA-256 hash.

Running the script again without changing the file should produce the same hash.

## 8. Ethical and Legal Considerations

FileWatch is intended for educational purposes and authorized file integrity monitoring.

Only monitor files, folders, and systems that you own or have explicit permission to access and test.

Unauthorized access, monitoring, or modification of systems may violate applicable laws.

This project uses a dedicated local test directory to demonstrate file integrity concepts safely.

## 9. Limitations

- The current version calculates and displays hashes but does not permanently store a baseline.
- It does not automatically detect modifications between separate executions.
- It monitors files in the specified directory, not the entire operating system.

## 10. Future Improvements

- Store original hashes in a baseline database.
- Compare current hashes against previously recorded hashes.
- Detect created, modified, and deleted files.
- Generate alerts when changes are detected.
- Add logging functionality.## 12. Screenshots

### Normal Execution
![Normal Execution](screenshots/Normal_execution.png)

### Modified directory
![Modified Directory](screenshots/Test_a_missing_directory.png)

### Error Handling
![Missing File](screenshots/Test_a_missing_file.png)

### Hash Verification
![Hash Verification](screenshots/Hash_verification.png)

### Hash Calculate the hash using Linux
![Hash Calculating](screenshots/Calculate_the_hash_using_Linux.png)


## 11. Author

Kanza Lbasri

Cybersecurity Student

GitHub: https://github.com/KANZALBASRI
