import os
import shutil

def copy_static_to_public():
    copy_directory("static", "public")

def copy_directory(src, dest):
    reset_directory(dest)
    copy_directory_files(src, dest)

def reset_directory(dest):
    if os.path.exists(dest):
        print(f"Deletion of existing {dest} directory...")
        shutil.rmtree(dest)
    print(f"Creation of new {dest} directory...")
    os.mkdir(dest)

def copy_directory_files(src, dest):
    elements = os.listdir(src)
    for element in elements:
        path_element = os.path.join(src, element)
        if os.path.isfile(path_element):
            print(f"From {src} to {dest} : creation of file {element}")
            shutil.copy(path_element, dest)
        elif os.path.isdir(path_element) :
            print(f"From {src} to {dest} : creation of directory {element}")
            new_destination = os.path.join(dest, element)
            os.mkdir(new_destination)
            copy_directory_files(path_element, new_destination)