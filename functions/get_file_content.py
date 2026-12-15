import os
from pathlib import Path





def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs= os.path.abspath(working_directory)
        target_dir= os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir == False:
            raise Exception (f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
        elif os.path.isfile(target_dir) == False:
            print(target_dir)
            raise Exception ( f'Error: "{file_path}" is not a directory')
        else:
            
            MAX_CHARS=10_000
            get_file_content=""
            
            #fullpath=os.path.join(target_dir, x)
            with open(target_dir, "r") as f:
                file_content=f.read(MAX_CHARS)
                if f.read(1):
                    file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                get_file_content+=file_content
            return file_content


    except Exception as e:
        return str(e)
    

