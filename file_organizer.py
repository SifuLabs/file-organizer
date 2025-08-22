
import os
import shutil

# Define file type categories and their extensions
CATEGORIES = {
	'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg', '.webp'],
	'Videos': ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv', '.webm', '.mpeg', '.mpg'],
	'Documents': ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt', '.csv', '.md', '.rtf', '.odt'],
	'Music': ['.mp3', '.wav', '.aac', '.flac', '.ogg', '.wma', '.m4a'],
	'Archives': ['.zip', '.rar', '.tar', '.gz', '.7z', '.bz2', '.xz'],
	'Scripts': ['.py', '.js', '.ts', '.sh', '.bat', '.ps1', '.rb', '.pl', '.php', '.java', '.c', '.cpp', '.cs', '.go'],
	'Executables': ['.exe', '.msi', '.apk', '.app', '.deb', '.rpm'],
}

def get_category(filename):
	ext = os.path.splitext(filename)[1].lower()
	for category, extensions in CATEGORIES.items():
		if ext in extensions:
			return category
	return 'Others'

def organize_files(base_path):
	for item in os.listdir(base_path):
		item_path = os.path.join(base_path, item)
		if os.path.isfile(item_path):
			category = get_category(item)
			category_folder = os.path.join(base_path, category)
			os.makedirs(category_folder, exist_ok=True)
			dest_path = os.path.join(category_folder, item)
			# Avoid overwriting files with the same name
			if os.path.exists(dest_path):
				base, ext = os.path.splitext(item)
				i = 1
				while True:
					new_name = f"{base} ({i}){ext}"
					dest_path = os.path.join(category_folder, new_name)
					if not os.path.exists(dest_path):
						break
					i += 1
			shutil.move(item_path, dest_path)

if __name__ == "__main__":
	organize_files(os.getcwd())
