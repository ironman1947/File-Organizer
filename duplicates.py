import os
import hashlib
from logger import write_log

def calculate_hash(file_path):
    hash_sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                hash_sha256.update(chunk)
        return hash_sha256.hexdigest()
    except Exception:
        return None

def find_duplicates(directory):
    hashes = {}
    duplicates = []
    
    for root, _, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            file_hash = calculate_hash(file_path)
            
            if file_hash:
                if file_hash in hashes:
                    duplicates.append((file_path, hashes[file_hash]))
                    write_log(f"Duplicate found: {file_path} is identical to {hashes[file_hash]}")
                else:
                    hashes[file_hash] = file_path
                    
    return duplicates