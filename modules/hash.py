import hashlib

# text = "Hello, World!"
# # Create a SHA-256 hash object
# hash_object = hashlib.sha256(text.encode())

# hash_digest = hash_object.hexdigest()

# print(f"from text: {text} we get SHA-256 Hash: {hash_digest}")


def hash_file(file_path):
    """Create the SHA-256 hash object"""
    hash_object = hashlib.new("sha256")
    with open(file_path, "rb") as file: 
        while True: 
            chunk = file.read(1024)
            if chunk == b"":
                break
            hash_object.update(chunk)
    return hash_object.hexdigest()

def verify_integrity(file1, file2):
    hash1 = hash_file(file1)
    hash2 = hash_file(file2)
    print(f"Checking integrity between {file1} and {file2}")
    if hash1 == hash2:
        return "The files are identical."
    return "The files are modified. Possibly unsafe."

if __name__ == "__main__":
    print(f"Hash of file1.txt: {hash_file('../sample_files/file1.txt')}")
    print(verify_integrity('../sample_files/file1.txt', '../sample_files/file2.txt'))
    print(verify_integrity('../sample_files/file1.txt', '../sample_files/file3.txt'))

