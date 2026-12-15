import os

from config import MAX_CHARS





def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs= os.path.abspath(working_directory)
        target_dir= os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir == False:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_dir) == False:
            print(target_dir)
            return f'Error: "{file_path}" is not a directory'
                    
           
        with open(target_dir, "r") as f:
            file_content=f.read(MAX_CHARS)
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                
        return file_content


    except Exception as e:
        return f'Error: reading file "{file_path}": {e}'
    
### JSON for the LLM ###

schema_get_file_content={
    "type" : "function",
    "function" : {
        "name": "get_file_content",
        "description" : "Read the contents of the certain file",
        "parameters":{
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read the content, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"],
        },
        
    },

}




