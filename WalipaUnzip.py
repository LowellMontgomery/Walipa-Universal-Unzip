import zipfile
import os
import requests
from io import BytesIO

def universal_unzip(file_source, output_dir="unzipped_data"):
    """
    Unzips a file from a local path or a direct URL.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created directory: {output_dir}")

    try:
        # Check if the source is a URL
        if file_source.startswith("http"):
            print(f"Fetching file from URL: {file_source}")
            # Note: GDrive links may require manual download if they have 'confirm' screens
            response = requests.get(file_source)
            response.raise_for_status()
            z = zipfile.ZipFile(BytesIO(response.content))
        else:
            # Assume it's a local file path
            print(f"Opening local file: {file_source}")
            z = zipfile.ZipFile(file_source, 'r')
        
        z.extractall(output_dir)
        print(f"Successfully unzipped to: {output_dir}")
        print("Initial files extracted:", z.namelist()[:5])
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("--- Walipa Universal Unzip Protocol ---")
    source = input("Enter the local path (e.g., takeout-part1.zip) or URL: ").strip()
    destination = input("Enter output folder name (default: unzipped_data): ").strip() or "unzipped_data"
    universal_unzip(source, destination)
