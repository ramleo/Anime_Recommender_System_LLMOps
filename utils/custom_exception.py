import sys


class CustomException(Exception):
    def __init__(self, message:str, error_detail:Exception=None):
        self.error_message = self.get_detailed_error_message(message, error_detail)
        super().__init__(message, error_detail)

    @staticmethod
    def get_detailed_error_message(message, error_detail):
        _, _, exec_tb = sys.exc_info()
        file_name = exec_tb.tb_frame.f_code.co_filename
        line_number = exec_tb.tb_lineno

        return (
            f"{message} | "
            f"Error: {error_detail} | "
            f"File name: {file_name} | "
            f"Line number: {line_number}"
        )
    
    def __str__(self):
        return self.error_message