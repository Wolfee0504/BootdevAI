import os
from pathlib import Path

def file_record(filepath: list[str], target_dir: str):
    new_lst=[]
    for x in filepath:
        full_path=os.path.join(target_dir,x)
        size=os.path.getsize(full_path)
        is_dir=os.path.isdir(full_path)
        new_lst.append(f' - {x}: file_size={size} bytes, is_dir={is_dir}')
    return "\n".join(new_lst)




def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs= os.path.abspath(working_directory)
        target_dir= os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir == False:
            raise Exception (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        elif os.path.isdir(target_dir) == False:
            raise Exception ( f'Error: "{directory}" is not a directory')
        else:            
            print( f'Success: "{directory}" is within the working directory')
            lst= os.listdir(target_dir)
            #print (lst)
            new_lst=file_record(lst, target_dir)
            return new_lst         

    except Exception as e:
        return str(e)


### JSON for the LLM ###

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "List files and directories",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


        


    

