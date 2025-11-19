import html
import json

class Display_Helper: 

    def wrap(self, long_string, pre=False):
        """Print text with word wrapping (simplified for terminal)"""
        print(long_string)

    def text_file(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text_string = file.read()

            print(f"\n{file_path}:")
            print("-" * 60)
            print(text_string)
            print("-" * 60)

        except FileNotFoundError:
            print(f"The file {file_path} was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def json_file(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text_string = file.read()
                
            formatted_json = json.dumps(json.loads(text_string), indent=4)

            print(f"\n{file_path}:")
            print("-" * 60)
            print(formatted_json)
            print("-" * 60)

        except FileNotFoundError:
            print(f"The file {file_path} was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")