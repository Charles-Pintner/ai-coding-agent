from functions.get_files_info import get_files_info

print(get_files_info("calculator", "."))      # Should not give an error
print(get_files_info("calculator", "../"))    # Should give a "Cannot list" error
print(get_files_info("calculator", "main.py")) # Should give a "not a directory" error