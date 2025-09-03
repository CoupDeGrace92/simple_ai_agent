import os


def get_files_info(working_directory, directory="."):
    
    abs_working_dir = os.path.abspath(os.path.expanduser(working_directory))
    abs_target = os.path.abspath(os.path.join(abs_working_dir, directory))
    
    try:
        if os.path.commonpath([abs_target, abs_working_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(abs_target) == False:
            return f'Error: "{directory}" is not a directory'
        
        dir_list = os.listdir(abs_target)
        dir_contents = ''
        
        for i in dir_list:
            if dir_contents == '':
                full = os.path.join(abs_target, i)
                dir_contents = f'- {i}: file_size={os.path.getsize(full)} bytes, is_dir={os.path.isdir(full)}'
            else:
                full = os.path.join(abs_target, i)
                dir_contents = dir_contents + f'\n- {i}: file_size={os.path.getsize(full)} bytes, is_dir={os.path.isdir(full)}'
    
        return(dir_contents)

    except Exception as e:
        return f'Error: {str(e)}'
    

#Testing the function
if __name__ == "__main__":
    result = get_files_info("calculator",".")
    print(result)
