import os

def save_uploaded_file(file, path="media/"):
    os.makedirs(path, exist_ok=True)

    file_path = os.path.join(path, file.name)

    with open(file_path, "wb+") as destination:
        for chunk in file.chunks():
            destination.write(chunk)

    return file_path