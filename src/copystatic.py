import os
import shutil

def copy_files_recursive(source_dir_path, dest_dir_path):
    if not os.path.exists(source_dir_path):
        raise Exception("Path doesnt exist")
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    for name in os.listdir(source_dir_path):
        full_source_path = os.path.join(source_dir_path,name)
        full_dest_path = os.path.join(dest_dir_path,name)
        if os.path.isfile(full_source_path):
            print(full_source_path, "is a file")
            shutil.copy(full_source_path,full_dest_path)
        else:
            print(full_source_path,"is a directory")
            copy_files_recursive(full_source_path,full_dest_path)
