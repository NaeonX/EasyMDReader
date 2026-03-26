import os

class FileOperations:
    def __init__(self):
        pass
    
    def open_file(self, file_path):
        """Open a Markdown file and return its content"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return content
        except Exception as e:
            raise Exception(f'Error opening file: {str(e)}')
    
    def save_file(self, file_path, content):
        """Save content to a Markdown file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            raise Exception(f'Error saving file: {str(e)}')
    
    def get_file_name(self, file_path):
        """Get the file name from a file path"""
        if file_path:
            return os.path.basename(file_path)
        return None