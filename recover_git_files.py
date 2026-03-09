import subprocess
import os

# Create folder to store recovered files
output_dir = "recovered_files"
os.makedirs(output_dir, exist_ok=True)

# Run git fsck to get dangling blobs
result = subprocess.run(
    ["git", "fsck", "--lost-found"],
    capture_output=True,
    text=True
)

lines = result.stdout.splitlines()

blob_hashes = []

for line in lines:
    if "dangling blob" in line:
        blob_hash = line.split()[-1]
        blob_hashes.append(blob_hash)

print(f"Found {len(blob_hashes)} blobs")

# Recover each blob
for blob in blob_hashes:
    try:
        content = subprocess.check_output(["git", "show", blob])
        file_path = os.path.join(output_dir, f"{blob}.txt")

        with open(file_path, "wb") as f:
            f.write(content)

        print(f"Recovered blob {blob}")

    except Exception as e:
        print(f"Failed to recover {blob}: {e}")

print("Recovery complete. Check the recovered_files folder.")