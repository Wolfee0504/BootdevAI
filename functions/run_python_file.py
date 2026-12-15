
###     Run Python      ###
# If you thought allowing an LLM to write files was a bad idea...
# You ain't seen nothin' yet! (Praise the basilisk.)
# It's time to build the functionality for our agent to run arbitrary Python code.
# Now, it's worth pausing to point out the inherent security risks here. We have a few things going for us:
# We'll only allow the LLM to run code in a specific directory (the working_directory).
# We'll use a 30-second timeout to prevent it from running indefinitely.
# But aside from that... yes, the LLM can run arbitrary code that we place (or it places) in the working directory... so be careful. As long as you use this AI agent only for the simple tasks we're doing in this course, you should be fine.
# Do not give this program to others for them to use! It doesn't have all the security and safety features that a production AI agent would have. This is for learning purposes only.


import os
import subprocess



def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs= os.path.abspath(working_directory)
        target_dir= os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_dir) == False:
            print(target_dir)            
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        if args is not None:
            #print("extra_args:", args)
            command.extend(args)
        try:
            command_result= subprocess.run(command, capture_output=True, text=True, timeout=30)
        except Exception as e:
            return f"subprocess.run elhasalt... de csúnyán!"
        if command_result.check_returncode():
            outputtext = "Process exited with code X"
        if command_result.stdout == None and command_result.stderr == None:
            outputtext = "No output produced"
        else:
            outputtext = f'STDOUT: {command_result.stdout}, STDERR: {command_result.stderr}'
        return outputtext


    except Exception as e:
        return f'Error: executing Python file: {e}'



### JSON for the LLM ###


schema_run_python_file={
    "type" : "function",
    "function" : {
        "name": "run_python_file",
        "description" : "Execute Python files with optional arguments",
        "parameters":{
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to start th python file, relative to the working directory (default is the working directory itself)",
                },
                "args" : {
                    "type" : "array",
                    "items": {
                        "type":"string",
                        "description": "Optional argument for the file running",
                    },
                },
            },
            "required": ["file_path"],
        },
        
    },
}


    


