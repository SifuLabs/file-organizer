# File Organizer

A simple Python script to organize files in a directory by their type (e.g., Videos, Images, Documents, etc.).

## How It Works
- When you run `file_organizer.py`, it scans the current directory.
- Files are moved into folders based on their type (e.g., `Images`, `Videos`, `Documents`, etc.).
- If a file type is not recognized, it is moved to an `Others` folder.
- If a file with the same name already exists in the destination folder, a number is appended to the filename to avoid overwriting.

## Usage
1. Place `file_organizer.py` in the directory you want to organize.
2. Open a terminal in that directory.
3. Run:
   ```powershell
   python file_organizer.py
   ```

## Customizing File Organization

The file type categories and their associated extensions are defined in the `CATEGORIES` dictionary at the top of `file_organizer.py`:

```python
CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', ...],
    'Videos': ['.mp4', '.mov', ...],
    # ...
}
```

### To Add a New Category:
1. Add a new key-value pair to the `CATEGORIES` dictionary. For example:
   ```python
   'Fonts': ['.ttf', '.otf', '.woff'],
   ```

### To Add Extensions to an Existing Category:
1. Add the new extension(s) to the appropriate list. For example, to add `.heic` to Images:
   ```python
   'Images': ['.jpg', '.jpeg', '.png', '.heic', ...],
   ```

### To Change Folder Names:
- Edit the keys in the `CATEGORIES` dictionary. The folder name will match the key.

## License
MIT License
"# file-organizer" 
