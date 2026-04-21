class FileWrapper:
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        with open(self.filename, 'r') as file:
            return file.read()

    def write(self, content):
        with open(self.filename, 'w') as file:
            file.write(content)

    def append(self, content):
        with open(self.filename, 'a') as file:
            file.write(content)

    def delete(self):
        import os
        os.remove(self.filename)

    def rename(self, new_filename):
        import os
        os.rename(self.filename, new_filename)

    def copy(self, new_filename):
        with open(self.filename, 'r') as file:
            content = file.read()
        with open(new_filename, 'w') as file:
            file.write(content)

    def get_size(self):
        import os
        return os.path.getsize(self.filename)

    def get_creation_time(self):
        import os
        import datetime
        return datetime.datetime.fromtimestamp(os.path.getctime(self.filename))

    def get_last_modified_time(self):
        import os
        import datetime
        return datetime.datetime.fromtimestamp(os.path.getmtime(self.filename))

    def exists(self):
        import os
        return os.path.exists(self.filename)

    def is_file(self):
        import os
        return os.path.isfile(self.filename)

    def is_directory(self):
        import os
        return os.path.isdir(self.filename)

    def get_file_extension(self):
        import os
        return os.path.splitext(self.filename)[1]

    def get_file_name(self):
        import os
        return os.path.basename(self.filename)

file = FileWrapper('example.txt')
print(file.read())
file.write('Hello, World!')
print(file.read())
file.append('\nThis is appended text')
print(file.read())
file.rename('new_example.txt')
file.copy('copied_example.txt')
print(file.get_size())
print(file.get_creation_time())
print(file.get_last_modified_time())
print(file.exists())
print(file.is_file())
print(file.is_directory())
print(file.get_file_extension())
print(file.get_file_name())