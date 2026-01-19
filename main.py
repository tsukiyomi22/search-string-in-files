import os
import re
from typing import Optional, List

def search_string_in_files(pattern: str, root_dir: str) -> Optional[List[str]]:
    """
    Search for a pattern in files recursively.

    Args:
        pattern (str): The pattern to search for.
        root_dir (str): The root directory to start the search from.

    Returns:
        List[str]: A list of file paths where the pattern was found.
    """

    # Initialize an empty list to store the file paths
    found_files: List[str] = []

    # Walk through the directory tree starting from the root directory
    for dirpath, _, filenames in os.walk(root_dir):
        # Iterate over each file in the current directory
        for filename in filenames:
            # Construct the full path of the file
            filepath = os.path.join(dirpath, filename)

            try:
                # Open the file and read its contents
                with open(filepath, 'r') as file:
                    content = file.read()

                    # Use regular expression to search for the pattern
                    if re.search(pattern, content):
                        # If the pattern is found, add the file path to the list
                        found_files.append(filepath)
            except Exception as e:
                # Handle any exceptions that occur while reading the file
                print(f"Error occurred while processing {filepath}: {str(e)}")

    return found_files


def main() -> None:
    """
    The main entry point of the script.
    """

    if __name__ == "__main__":
        # Example usage: Search for "hello" in all .txt files starting from the current directory
        pattern = "hello"
        root_dir = os.getcwd()

        found_files = search_string_in_files(pattern, root_dir)

        if found_files:
            print(f"The string '{pattern}' was found in the following files:")
            for file in found_files:
                print(file)
        else:
            print(f"No occurrences of '{pattern}' were found.")


if __name__ == "__main__":
    main()