import unittest
from functions.get_files_info import get_files_info

class TestGetFileInfo(unittest.TestCase):
    
    def test_working_dir(self):
        result = get_files_info('calculator','.')
        self.assertRegex(result, r'- .+: file_size=\d+ bytes, is_dir=(True|False)', msg=result)

    def test_diff_dir(self):
        result = get_files_info('calculator', 'pkg')
        self.assertRegex(result, r'- .+: file_size=\d+ bytes, is_dir=(True|False)', msg=result)

    def test_outside_working_dir(self):
        result = get_files_info('calculator', '/bin')
        self.assertIn('Cannot list "/bin" as it is outside the permitted working directory', result)

    def test_parent_dir(self):
        result  = get_files_info('calculator', '../')
        self.assertIn('Cannot list "../" as it is outside the permitted working directory' ,result) 

if __name__ == "__main__":
    unittest.main()