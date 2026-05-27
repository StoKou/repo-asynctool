from datetime import datetime, timedelta
from typing import List, Dict, AnyStr, Union, Tuple, Any, Optional
import base64
import binascii
import hashlib
import hmac
import itertools
import locale
import random
import re
import string
import typing
import unicodedata

random.seed(42)

class StringManipulation:
    def __init__(self):
        """初始化数据结构和集合管理类"""
        self.config = {}  # 初始化为空json

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, StringManipulation):
            return False

        for attr_name in vars(self):
            if attr_name.startswith("_"):
                continue
            model_attr = getattr(self, attr_name)
            ground_truth_attr = getattr(value, attr_name)

            if model_attr != ground_truth_attr:
                return False

        return True

    def export_config(self) -> dict:
        """
        导出当前配置

        Returns:
            dict: 当前配置字典
        """
        return self.config.copy()

    def find_dict_max(self, d: Dict[int, float]) -> float:
        
            """Finds the maximum value in a dictionary, given its keys are integers.
        
        
        
            Args:
        
                d: The dictionary to find the maximum value in.
        
        
        
            Returns:
        
                The maximum value in the dictionary.
        
            """
        
            return max(d.values())

    def format_string_with_padding(self, string: str, padding_length: Union[int, float]) -> str:
        
            """Formats a string with padding.
        
        
        
            Args:
        
                string: The original string.
        
                padding_length: The total length of the string with padding.
        
            """
        
            return f"{string:>{padding_length}}"

    def elementwise_division(self, list_a: List[int], list_b: List[int]) -> List[float]:
        
            """Calculates the element-wise division of two lists of integers.
        
        
        
            Args:
        
                list_a: The first list of integers.
        
                list_b: The second list of integers.
        
        
        
            Returns:
        
                A list of floats representing the element-wise division of the first list by the second list.
        
            """
        
            return [a / b for a, b in zip(list_a, list_b)]

    def max_len_substring_same_char(self, s: str) -> int:
        
            """Calculates the maximum length of a substring of `s` that consists of only the same character.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                The maximum length of a substring of `s` that consists of only the same character.
        
            """
        
            char_counts: Dict[str, int] = {}
        
        
        
            max_len = 0
        
            for c in s:
        
                if c not in char_counts:
        
                    char_counts[c] = 1
        
                else:
        
                    char_counts[c] += 1
        
                max_len = max(max_len, char_counts[c])
        
        
        
            return max_len

    def extract_digits_from_string(self, input_string: Union[str, bytes]) -> str:
        
            """Extracts all the digits from a given string.
        
            Args:
        
                input_string: The input string to extract digits from.
        
            Returns:
        
                The extracted digits as a string.
        
            """
        
            return "".join(char for char in input_string if char.isdigit())

    def replace_non_printable_characters(self, text: str) -> str:
        
            """Replaces all non-printable characters with a single space and multiple spaces, tabs, and newlines with a single space.
        
        
        
            Args:
        
                text: The input text.
        
        
        
            Returns:
        
                The modified text.
        
            """
        
            text = re.sub(r'[^\x20-\x7E]+', ' ', text)
        
            text = re.sub(r'[\s\t\n]+', ' ', text)
        
        
        
            return text

    def repeat_str(self, n: Union[int, None], string: str) -> str:
        
            """
        
            Returns a new string with n copies of the original string.
        
            Args:
        
                n: The number of times to repeat the string.
        
                string: The string to repeat.
        
            """
        
            if not isinstance(n, int) or n < 1:
        
                return ""
        
            return string * n

    def convert_to_opposite_case(self, text: AnyStr) -> AnyStr:
        
            """Converts a string to the opposite case.
        
        
        
            Args:
        
                text: The input string.
        
        
        
            Returns:
        
                The input string with all lower-case characters replaced by their upper-case counterparts and vice-versa.
        
            """
        
            result = ""
        
            for char in text:
        
                if ord(char) >= 65 and ord(char) <= 90:
        
                    result += chr(ord(char) + 32)
        
                elif ord(char) >= 97 and ord(char) <= 122:
        
                    result += chr(ord(char) - 32)
        
                else:
        
                    result += char
        
            return result

    def reduce_whitespace(self, text: str) -> str:
        
            """Reduces repeated whitespace characters in a string.
        
            Replaces any sequence of whitespace characters with a single space, while preserving leading and trailing whitespace.
        
            Args:
        
                text: The input string.
        
            """
        
            return re.sub(r"\s+", " ", text.strip())

    def split_string_by_delimiter(self, s: str, delimiter: str) -> List[str]:
        
            """Splits a string `s` into substrings according to a provided delimiter `delimiter`.
        
        
        
            Args:
        
                s: The input string to be split.
        
                delimiter: The delimiter used to split the string.
        
            """
        
            substrings = s.split(delimiter)
        
            return substrings

    def madlib_transformer(self, template: str, words: List[str]) -> str:
        
            """Fills in the blanks in a template string with words from a list.
        
        
        
            Args:
        
                template: The template string containing underscores (_) denoting blanks to be filled in.
        
                words: The list of words to fill in the blanks.
        
        
        
            Returns:
        
                The filled-in template string.
        
            """
        
            blanks = re.findall(r'_+', template)
        
            for word in words:
        
                next_blank_index = template.find('_')
        
                if next_blank_index == -1:
        
                    break
        
                template = template.replace('_', word, 1)
        
        
        
            return template

    def string_replace(self, input_string: str, from_str: str, to_str: str) -> str:
        
            """Replaces all occurrences of a given substring in a string using regular expression matching.
        
        
        
            Args:
        
                input_string: A string containing the text where substring replacement should be performed.
        
                from_str: The substring to be replaced in the input string.
        
                to_str: The string to replace occurrences of `from_str` in the input string.
        
            """
        
            return re.sub(rf"\b{re.escape(from_str)}\b", to_str, input_string)

    def image_filename(self, index: Union[int, str], prefix: str = 'image', suffix: str = 'jpg') -> str:
        
            """Constructs a filename string with the given prefix and suffix.
        
        
        
            Args:
        
                index: The numeric index to be included in the filename.
        
                prefix: The prefix to be used in the filename. Defaults to 'image'.
        
                suffix: The suffix to be used in the filename. Defaults to 'jpg'.
        
            """
        
            if isinstance(index, int) and index >= 0:
        
                filename = f"{prefix}_{index}.{suffix}"
        
            else:
        
                filename = f"{prefix}_{index}.jpg"
        
            return filename

    def hash_string_using_md5(self, s: str) -> str:
        
            """Hashes a string using the md5 algorithm and returns the hexadecimal representation of the hash value.
        
        
        
            Args:
        
                s: The input string to be hashed.
        
        
        
            Returns:
        
                The hexadecimal representation of the hash value as a string.
        
            """
        
            md5_hash = hashlib.md5(s.encode('utf-8'))
        
            hash_value = md5_hash.hexdigest()
        
            return hash_value

    def replace_plus_with_plus(self, input_string: Union[str, bytes]) -> Union[str, bytes]:
        
            """Replaces all occurrences of the character '+' with the string "plus" in the input string.
        
        
        
            Args:
        
                input_string: The input string to be modified.
        
        
        
            Returns:
        
                The modified string with all occurrences of '+' replaced with "plus".
        
            """
        
            return input_string.replace("+", "plus")

    def quote_string(self, s: str) -> str:
        
            """Encloses a string in double quotes.
        
        
        
            Args:
        
                s: The string to enclose in double quotes.
        
        
        
            Returns:
        
                The string enclosed in double quotes.
        
            """
        
            return f'"{s}"'

    def calculate_concentration(self, mass: Union[int, float], volume: Union[int, float]) -> Union[int, float]:
        
            """Calculates the concentration of a protein sample given its mass and volume.
        
        
        
            Args:
        
                mass: The mass of the protein sample.
        
                volume: The volume of the protein sample.
        
        
        
            Returns:
        
                The concentration of the protein sample in units of mass per unit volume.
        
            """
        
            concentration = mass / volume
        
            return concentration

    def time_format(self, time: Union[float, int]) -> str:
        
            """Formats a time in seconds as a string with the format `HH:mm:ss.SSS`.
        
        
        
            Args:
        
                time: The time in seconds as a float or integer.
        
        
        
            Returns:
        
                The formatted time string.
        
            """
        
            milliseconds = int(time * 1000)
        
            seconds, milliseconds = divmod(milliseconds, 1000)
        
            minutes, seconds = divmod(seconds, 60)
        
            hours, minutes = divmod(minutes, 60)
        
            return f'{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:03d}'

    def capitalize_first_letter_of_every_word(self, string: str) -> str:
        
            """Capitalizes the first letter of every word in a string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The input string with the first letter of every word capitalized.
        
            """
        
            def capitalize_word(word: str) -> str:
        
                """Capitalizes the first letter of a word.
        
        
        
                Args:
        
                    word: The input word.
        
        
        
                Returns:
        
                    The input word with the first letter capitalized.
        
                """
        
                return word.title()
        
        
        
            words = string.split()
        
        
        
            capitalized_words = map(capitalize_word, words)
        
        
        
            return ' '.join(capitalized_words)

    def is_homogeneous(self, data: Any) -> bool:
        
            """Checks if a data structure is homogeneous, meaning it contains only a single type of value.
        
        
        
            Args:
        
                data: The data structure to check.
        
        
        
            Returns:
        
                True if the data structure is homogeneous, False otherwise.
        
            """
        
            if isinstance(data, list):
        
                element_type = type(data[0])
        
                return all(isinstance(element, element_type) for element in data)
        
            else:
        
                return isinstance(data, type(data))

    def generate_permutation_list(self, n: int) -> List[List[int]]:
        
            """Generates a list of all possible permutations of `n` numbers.
        
        
        
            Args:
        
                n: The number of elements in the permutations.
        
        
        
            Returns:
        
                A list of lists, where each list represents a single permutation.
        
            """
        
            return [list(permutation) for permutation in itertools.permutations(range(1, n + 1))]

    def output_string_formatted(self, text_list: List[str]) -> str:
        
            """Formats a list of strings such that they are output in the form:
        
        
        
            [
        
              'FirstString',
        
              'SecondString',
        
              'ThirdString'
        
            ]
        
        
        
            The function accepts a `text_list` argument and returns the formatted string. If the list is empty, the output is `[]`.
        
        
        
            Args:
        
                text_list: A list of strings to be formatted.
        
            """
        
            if len(text_list) == 0:
        
                return "[]"
        
            else:
        
                output = "["
        
                for string in text_list:
        
                    output += f'\n  "{string}"'
        
                output += "\n]"
        
                return output

    def integer_list_to_string(self, integer_list: List[int], file_path: Optional[str] = None) -> Optional[str]:
        
            """Converts a list of integers into a string representing a space-separated sequence of those integers.
        
            If a file path is provided as an optional parameter, the function saves the string in that file.
        
            If the file path is not provided, the function returns the string.
        
        
        
            Args:
        
                integer_list: A list of integers to be converted into a string.
        
                file_path: An optional file path to save the string.
        
        
        
            Returns:
        
                The string representing the space-separated sequence of integers, or None if the file path is provided.
        
            """
        
            string = " ".join([str(integer) for integer in integer_list])
        
            if file_path:
        
                with open(file_path, "w") as file:
        
                    file.write(string)
        
            else:
        
                return string

    def normalize_string(self, s: Union[str, bytes]) -> str:
        
            """Normalizes a string by replacing all non-alphanumeric characters with underscores and converting to lowercase.
        
            The function also groups repeated underscores and trims leading and trailing underscores.
        
            Args:
        
                s: The input string to be normalized.
        
            """
        
            normalized_string = re.sub(r"\W", "_", s)
        
            normalized_string = re.sub(r"__+", "_", normalized_string)
        
            normalized_string = normalized_string.strip("_")
        
            return normalized_string.lower()

    def generate_random_unique_string(self, ) -> str:
        
            """Generates a random 32-bit string from the alphabetic characters 'a-z' and 'A-Z' and digits '0-9'.
        
            Calculates the MD5 hash of the string and returns it if it is unique (i.e., it does not match any
        
            previously generated MD5 hashes).
        
            Returns:
        
                The MD5 hash of the random string.
        
            """
        
            alphabet = string.ascii_letters + string.digits
        
            random_string = ''.join(random.choice(alphabet) for _ in range(32))
        
            hash_object = hashlib.md5(random_string.encode())
        
            hash_digest = hash_object.hexdigest()
        
        
        
            return hash_digest

    def format_camel_case(self, string: str) -> str:
        
            """Formats the given input string as a "camelCase" string.
        
        
        
            The first letter of each word is capitalized and spaces are removed.
        
            Built-in functions like `str.capitalize`, `str.join`, or `str.title` are not used.
        
        
        
            Args:
        
                string: The input string to be formatted.
        
        
        
            Returns:
        
                The formatted string in camel case format.
        
            """
        
            words: List[str] = string.split()
        
            for i in range(len(words)):
        
                words[i] = words[i][0].upper() + words[i][1:]
        
            return "".join(words)

    def text_center(self, strings: Union[str, List[str]]) -> str:
        
            """Centers any number of strings on the screen, separated by a space.
        
            Args:
        
                strings: The strings to be centered.
        
            """
        
            if isinstance(strings, str):
        
                strings = [strings]
        
            max_len = max(len(s) for s in strings)
        
            width = max(max_len, 30)
        
            fill_char = ' '
        
            centered_strings = [s.center(width, fill_char) for s in strings]
        
            return '\n'.join(centered_strings)

    def format_directory(self, directory_path: str) -> str:
        
            """Formats a directory path into a string with each directory or file on a new line.
        
        
        
            Args:
        
                directory_path: The directory path to format.
        
        
        
            Returns:
        
                A string with each directory or file on a new line.
        
            """
        
            directory_path_parts: List[str] = directory_path.split('/')
        
            formatted_directory: str = ''
        
        
        
            for part in directory_path_parts:
        
                formatted_directory += part + '/' + '\n'
        
        
        
            return formatted_directory

    def reverse_line_by_word(self, line: str) -> str:
        
            """Reverses the words in a line without reversing the entire line.
        
        
        
            Args:
        
                line: The input line.
        
        
        
            Returns:
        
                The line with the words reversed.
        
            """
        
            words: List[str] = line.split()
        
            reversed_words: List[str] = [word[::-1] for word in words]
        
            return " ".join(reversed_words)

    def date_format(self, s: str) -> str:
        
            """Formats a date string from "YYYY-MM-DD" to "MM-DD-YYYY".
        
        
        
            Args:
        
                s: The input date string in the format "YYYY-MM-DD".
        
        
        
            Returns:
        
                The formatted date string in the format "MM-DD-YYYY".
        
            """
        
            year, month, day = s.split('-')
        
            return '-'.join([month, day, year])

    def count_differences(self, str1: str, str2: str) -> int:
        
            """Calculates the number of characters that are different between two strings.
        
            Args:
        
                str1: The first string.
        
                str2: The second string.
        
            Returns:
        
                The number of different characters between the two strings, or `-1` if the strings are not of equal length.
        
            """
        
            if len(str1) != len(str2):
        
                return -1
        
        
        
            difference_count = 0
        
            for i in range(len(str1)):
        
                if str1[i] != str2[i]:
        
                    difference_count += 1
        
        
        
            return difference_count

    def generate_random_string_of_length(self, length: int) -> str:
        
            """Generates a string of random characters with a given length.
        
            The characters are randomly selected from the ASCII lower-case alphabet (a-z),
        
            the ASCII upper-case alphabet (A-Z), and the numeric digits (0-9).
        
            Args:
        
                length: The length of the string to generate.
        
            """
        
            characters = string.ascii_lowercase + string.ascii_uppercase + string.digits
        
            return ''.join(random.choice(characters) for _ in range(length))

    def split_and_title(self, title: str) -> str:
        
            """Formats a title by capitalizing each word and joining them with spaces.
        
        
        
            Args:
        
                title: The title to be formatted.
        
        
        
            Returns:
        
                The formatted title.
        
            """
        
            words: List[str] = title.split()
        
            formatted_words: List[str] = [word.capitalize() for word in words]
        
            return ' '.join(formatted_words)

    def most_common_word(self, text: str) -> str:
        
            """Returns the most common word in the given text.
        
        
        
            The function is case-insensitive and can handle ties.
        
        
        
            Args:
        
                text: The input text.
        
        
        
            Returns:
        
                The most common word in the text.
        
            """
        
            words: List[str] = [word.strip().lower() for word in text.split()]
        
            word_counts: Dict[str, int] = {}
        
        
        
            for word in words:
        
                if word in word_counts:
        
                    word_counts[word] += 1
        
                else:
        
                    word_counts[word] = 1
        
        
        
            max_count: int = max(word_counts.values())
        
            most_common_words: List[str] = [word for word, count in word_counts.items() if count == max_count]
        
        
        
            return most_common_words[0]

    def calculate_with_exponentiation(self, x: float, y: float) -> float:
        
            """Calculates the result of x to the power of y.
        
        
        
            Args:
        
                x: The base number.
        
                y: The exponent.
        
        
        
            Returns:
        
                The result of x to the power of y.
        
            """
        
            return x ** y

    def scale_string(self, string: str) -> Union[float, None]:
        
            """Scales a string representation of a number to fit within the range [0, 1].
        
        
        
            Args:
        
                string: A string representation of a number in the range [0, 10].
        
        
        
            Returns:
        
                The scaled number as a float, or None if the input is not a valid number.
        
            """
        
            try:
        
                number = float(string)
        
                if number < 0 or number > 10:
        
                    raise ValueError("Input number is out of range")
        
                scaled_number = number / 10
        
        
        
                return scaled_number
        
            except ValueError:
        
                return None

    def split_on_camel_case(self, s: str) -> list[str]:
        
            """Splits a string into a list of words based on camel case.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                A list of words.
        
            """
        
            return re.findall(r"[A-Z]?[a-z]+|[A-Z]+", s)

    def first_occurrence_index(self, string: str, substring: str) -> Optional[int]:
        
            """Calculates the index of the first occurrence of a substring within a string.
        
            Args:
        
                string: The string to search in.
        
                substring: The substring to search for.
        
            """
        
            for i in range(len(string)):
        
                if string[i] == substring[0] and string[i:i+len(substring)] == substring:
        
                    return i
        
            return -1

    def count_bits(self, num: Union[int, float]) -> int:
        
            """Counts the number of 1 bits in the binary representation of a given number.
        
        
        
            Args:
        
                num: The number to count the bits of.
        
        
        
            Returns:
        
                The number of 1 bits in the binary representation of the given number.
        
            """
        
            return bin(int(num)).count("1")

    def apply_camel_case(self, text: str) -> str:
        
            """Applies camel case formatting to a string of words.
        
        
        
            Args:
        
                text: A string of words separated by spaces.
        
        
        
            Returns:
        
                The formatted string with camel case applied.
        
            """
        
            words: List[str] = text.split()  # Split the string into individual words
        
            capitalized_words: List[str] = [word[0].upper() + word[1:].lower() for word in words]  # Capitalize the first letter of each word, convert all other letters to lowercase
        
            return ''.join(capitalized_words)  # Join the words together and return the formatted string

    def assign_color(self, count: int) -> str:
        
            """Assigns a color to the count based on the number of items in the list.
        
        
        
            Args:
        
                count: The number of items in the list.
        
        
        
            Returns:
        
                A string that describes the color of the count.
        
            """
        
            if count <= 0:
        
                msg = "The number of items in the list is out of range."
        
            elif count <= 5:
        
                msg = "The number of items in the list is blue."
        
            elif count <= 10:
        
                msg = "The number of items in the list is green."
        
            else:
        
                msg = "The number of items in the list is out of range."
        
            return msg

    def first_non_empty_string(self, strings: List[Union[str, None]]) -> Union[str, None]:
        
            """Returns the first non-empty string from a list. If all strings in the list are empty or if the list is empty, the function returns None.
        
        
        
            Args:
        
                strings: A list of strings.
        
            """
        
            return next((string for string in strings if string), None)

    def do_something_special(self, s: str) -> str:
        
            """
        
            Modifies a string based on its content.
        
            If the string is 'hello world' with optional leading or trailing whitespace,
        
            it returns 'hi world'. If the string is 'hello there' with optional leading
        
            or trailing whitespace, it returns 'hi there'. Otherwise, it returns
        
            'nothing special'.
        
        
        
            Args:
        
                s: The input string.
        
            """
        
            if re.match(r'^\s*hello world\s*$', s):
        
                return 'hi world'
        
            elif re.match(r'^\s*hello there\s*$', s):
        
                return 'hi there'
        
            else:
        
                return 'nothing special'

    def remove_control_chars_and_pad(self, s: str) -> str:
        
            """
        
            Removes all control characters from a string and pads it with 16 spaces on both sides.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                The input string with all control characters removed and padded with 16 spaces on both sides.
        
            """
        
            filtered_str = ''.join(c for c in s if unicodedata.category(c) != 'Cc')
        
            padded_str = " " * 16 + filtered_str + " " * 16
        
        
        
            return padded_str

    def duplicate_string(self, string: Union[str, None]) -> Union[str, None]:
        
            """Duplicates each character in a string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                A string where each character is duplicated. If the input string is `None` or not a string,
        
                the function returns `None`. If the input string is empty, the function returns the empty string.
        
            """
        
            if string is None or not isinstance(string, str):
        
                return None
        
            if not string:
        
                return ''
        
        
        
            return ''.join(c * 2 for c in string)

    def group_by_first_char(self, strings: List[str]) -> Dict[str, List[str]]:
        
            """Groups a list of strings by their first character, similar to a phone book.
        
            Args:
        
                strings: A list of strings to be grouped.
        
            Returns:
        
                A dictionary with keys as letters, and values as lists of strings starting with the same letter, sorted in lexicographical order.
        
            """
        
            grouped = {}
        
            for s in strings:
        
                first_char = s[0]
        
                if first_char not in grouped:
        
                    grouped[first_char] = []
        
                grouped[first_char].append(s)
        
            return grouped

    def sort_by_len_and_lex(self, list_of_strings: List[str]) -> List[str]:
        
            """Sorts a list of strings by length in ascending order, and for strings of equal length, sorts them lexicographically.
        
        
        
            Args:
        
                list_of_strings: The list of strings to be sorted.
        
        
        
            Returns:
        
                The sorted list of strings.
        
            """
        
            sorted_list = sorted(list_of_strings, key=lambda x: (len(x), x))
        
            return sorted_list

    def convert_to_format(self, input_list: List[str]) -> str:
        
            """Converts a list of strings to a single string, where each string is formatted as follows:
        
            `"{1}: {2}"`. The first string should be the string representation of the list index,
        
            the second should be the original list string, and there should be no comma or space
        
            between the two. For example, the input list ["a", "b", "c"] should result in the output
        
            string "0: a1: b2: c".
        
        
        
            Args:
        
                input_list: A list of strings to be converted.
        
        
        
            Returns:
        
                A single string formatted as described above.
        
            """
        
            return ' '.join([f'{i}: {s}' for i, s in enumerate(input_list)])

    def split_string_by_pattern(self, string: str, pattern: str) -> list:
        
            """Splits a string into a list of strings by a given regular expression pattern.
        
            Args:
        
                string: The input string.
        
                pattern: The regular expression pattern to split the string by.
        
            Returns:
        
                A list of strings that do not match the specified pattern.
        
            """
        
            return [s for s in re.split(pattern, string) if s]

    def generate_integer_string(self, integer: int) -> str:
        
            """Generates a string representation of a given integer.
        
            Args:
        
                integer: The integer to be represented as a string.
        
            """
        
            if integer == 0:
        
                return "0"
        
            elif integer < 0:
        
                return "-" + str(abs(integer))
        
            else:
        
                return "+" + str(integer)

    def altered_string(self, s: str) -> str:
        
            """
        
            Alters a string by keeping the first 3 characters as-is, and alternating the case of the remaining characters.
        
            If the length of `s` is less than 3, the function returns `s` as-is.
        
        
        
            Args:
        
                s: The input string.
        
            """
        
            return s[:3] + ''.join([c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(s[3:])])

    def simplify_string_replace(self, string: str, given_letter: str, replacement_letter: str) -> str:
        
            """Performs a simplified string replacement operation.
        
            Replaces all occurrences of the given letter in the string with the replacement letter.
        
            If the given letter doesn't exist in the string, the function simply returns the original string.
        
        
        
            Args:
        
                string: The input string.
        
                given_letter: The letter to be replaced.
        
                replacement_letter: The letter to replace the given letter with.
        
            """
        
            if given_letter not in string:
        
                return string
        
        
        
            replaced_string = ''
        
            for character in string:
        
                if character == given_letter:
        
                    replaced_string += replacement_letter
        
                else:
        
                    replaced_string += character
        
        
        
            return replaced_string

    def is_hashable(self, obj: Any) -> bool:
        
            """Checks if the given object is hashable.
        
        
        
            Args:
        
                obj: The object to check.
        
        
        
            Returns:
        
                True if the object is hashable, False otherwise.
        
            """
        
            try:
        
                hash(obj)
        
                return True
        
            except AttributeError:
        
                return False
        
            except Exception:
        
                return False

    def get_euro_date(self, date_str: str) -> str:
        
            """
        
            Converts a date string from US format to European format.
        
        
        
            Args:
        
                date_str: The date string in US format.
        
        
        
            Returns:
        
                The date string in European format.
        
            """
        
            locale.setlocale(locale.LC_ALL, '')  # Use the default locale
        
        
        
            date_formats = ['%m/%d/%Y', '%m/%d/%y', '%b %d, %Y', '%b %d, %y']
        
            for date_format in date_formats:
        
                try:
        
                    date_obj = datetime.strptime(date_str, date_format)
        
                    return date_obj.strftime('%d.%m.%Y')
        
                except ValueError:
        
                    continue
        
        
        
            raise ValueError('Invalid date format')

    def pad_string_left(self, s: AnyStr, n: int) -> AnyStr:
        
            """Pads a string on the left with spaces until it becomes `n` characters long.
        
        
        
            Args:
        
                s: The string to pad.
        
                n: The desired length of the padded string.
        
        
        
            Returns:
        
                The padded string.
        
            """
        
            if len(s) < n:
        
                return s.rjust(n, ' ')  # Pad on the left with spaces
        
            return s  # If length of s is already greater than or equal to n, return s as is

    def modified_string(self, text: Union[str, None]) -> str:
        
            """Modifies a string based on whether it starts with "Hello".
        
        
        
            Args:
        
                text: The input string.
        
        
        
            Returns:
        
                A modified string.
        
            """
        
            if text is None:
        
                return "Hello, world!"
        
            if text.startswith("Hello"):
        
                return "Hello, world!"
        
            else:
        
                return f"Hello, {text}!"

    def hmac_sha256(self, message: str, secret: str) -> str:
        
            """Generates a hash-based message authentication code (HMAC) using SHA256 for a given message, secret key, and base64 encoding.
        
            Args:
        
                message: The message to be authenticated.
        
                secret: The secret key used to generate the HMAC.
        
            """
        
            h = hmac.new(secret.encode(), message.encode(), digestmod=hashlib.sha256)
        
            digest = h.hexdigest()
        
            return base64.b64encode(digest.encode()).decode()

    def format_pretty_time(self, duration_seconds: Union[int, float]) -> str:
        
            """Formats a duration in seconds into a string representing hours, minutes, and seconds.
        
            Args:
        
                duration_seconds: The duration in seconds.
        
            Returns:
        
                A formatted string representing the duration in hours, minutes, and seconds.
        
            """
        
            hours = duration_seconds // 3600
        
            remaining_seconds = duration_seconds % 3600
        
            minutes = remaining_seconds // 60
        
            seconds = remaining_seconds % 60
        
            return f"{hours:02}:{minutes:02}:{seconds:02}"

    def split_str_custom(self, string: str, separator: str) -> List[str]:
        
            """Splits a string based on a separator character and returns a list of strings.
        
            Args:
        
                string: The input string to be split.
        
                separator: The separator character.
        
            """
        
            result = []
        
            prev_idx = 0
        
        
        
            for i, char in enumerate(string):
        
                if char == separator:
        
                    result.append(string[prev_idx:i])
        
                    prev_idx = i + 1
        
        
        
            result.append(string[prev_idx:])
        
            return result

    def multiply_string(self, str_input: str, n: int) -> str:
        
            """Multiplies a string by a given integer.
        
        
        
            Args:
        
                str_input: The input string to be multiplied.
        
                n: The number of times to repeat the string.
        
        
        
            Returns:
        
                The input string repeated `n` times.
        
            """
        
            result: List[str] = []
        
            for _ in range(n):
        
                result.append(str_input)
        
            return ''.join(result)

    def hex_sha256(self, data: str) -> str:
        
            """Computes the SHA-256 hash of a string and returns it as a hexadecimal string.
        
        
        
            Args:
        
                data: The input string.
        
        
        
            Returns:
        
                The SHA-256 hash of the input string as a hexadecimal string.
        
            """
        
            hashed = hashlib.sha256(data.encode()).digest()
        
            return binascii.hexlify(hashed).decode()

    def strip_and_replace_spaces(self, s: Union[str, bytes]) -> str:
        
            """
        
            Removes the leading and trailing white spaces from a given string.
        
            If the string contains multiple consecutive white spaces, then replace them with a single space.
        
            Raises an exception if the string contains non-ASCII characters.
        
        
        
            Args:
        
                s: The input string.
        
            """
        
            try:
        
                return s.strip().replace('  ', ' ')  # Replace consecutive white spaces with a single space
        
            except UnicodeEncodeError:
        
                raise Exception("String contains non-ASCII characters.")

    def add_commas_to_string(self, s: str) -> str:
        
            """Adds commas to the beginning and end of a string, and after each word.
        
            Leaves commas in the string if they appear in the word itself.
        
            Args:
        
                s: The input string.
        
            """
        
            s = re.sub(r",\s*", " , ", s)
        
            return f",{s},"

    def csv_format(self, string_list: List[str]) -> str:
        
            """Converts a list of strings into a string of comma-separated values (CSV) format.
        
            If a string includes a comma, double quotation marks, or a line break, wrap the string in double quotation marks,
        
            with any internal double quotation marks escaped with another double quotation mark.
        
            Args:
        
                string_list: A list of strings to be converted to CSV format.
        
            """
        
            csv_list = []
        
            for string in string_list:
        
                if ',' in string or '"' in string or '\n' in string:
        
                    string = string.replace('"', '""')
        
                    string = f'"{string}"'
        
                csv_list.append(string)
        
            return ','.join(csv_list)

    def count_letters_and_digits(self, string: str) -> tuple:
        
            """Counts the number of letters and digits in a given string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                A tuple containing the number of letters and digits in the string.
        
            """
        
            letters: List[str] = [char for char in string if char.isalpha()]
        
            digits: List[str] = [char for char in string if char.isdigit()]
        
            return len(letters), len(digits)

    def random_string(self, length: int, charset: str = string.ascii_letters + string.digits + string.punctuation) -> str:
        
            """Generates a random string of given length and with characters from a given set.
        
            If no set is provided, uses the standard alphabet (uppercase and lowercase letters, digits, and punctuation).
        
            Args:
        
                length: The length of the random string to generate.
        
                charset: The set of characters to use for generating the random string.
        
            """
        
            result = []
        
            for _ in range(length):
        
                result.append(random.choice(charset))
        
            return "".join(result)

    def shift_letters(self, input_string: str) -> str:
        
            """
        
            Replaces every letter in the input string with the letter following it in the alphabet.
        
            The function does not change the case of the letter, and loops back to 'a' from 'z'.
        
        
        
            Args:
        
                input_string: The input string.
        
        
        
            Returns:
        
                The string with every letter replaced by the letter following it in the alphabet.
        
            """
        
            output_string = ""
        
            for letter in input_string:
        
                letter_value = ord(letter)
        
                new_value = letter_value + 1
        
                new_letter = chr(new_value)
        
                output_string += new_letter
        
            return output_string

    def intersects(self, intervals: List[Tuple[int, int]]) -> bool:
        
            """Checks if any two intervals in the given list intersect.
        
        
        
            Args:
        
                intervals: A list of time intervals, where each interval is represented by a tuple of two integers.
        
        
        
            Returns:
        
                True if any two intervals intersect, False otherwise.
        
            """
        
            for i in range(len(intervals) - 1):
        
                for j in range(i + 1, len(intervals)):
        
                    a, b = intervals[i]
        
                    c, d = intervals[j]
        
                    if a <= d and c <= b:
        
                        return True
        
            return False

    def hex_str(self, n: Union[int, float]) -> str:
        
            """Returns a hexadecimal string representation of the number.
        
        
        
            Args:
        
                n: The number to convert to hexadecimal.
        
            """
        
            return hex(int(n))

    def cut_string(self, string: str, length: int) -> str:
        
            """Cuts a string at the nearest word boundary to the specified length.
        
        
        
            Args:
        
                string: The input string.
        
                length: The desired length of the output string.
        
        
        
            Returns:
        
                The input string, cut at the nearest word boundary to the specified length.
        
                If the length is less than or equal to 0, an empty string is returned.
        
            """
        
            if length <= 0:
        
                return ""
        
            words: List[str] = string.split()
        
            current_length: int = 0
        
            for i, word in enumerate(words):
        
                current_length += len(word) + 1  # Add one for the space
        
                if current_length > length:
        
                    return " ".join(words[:i])
        
            return string

    def replace_consecutive_whitespace(self, s: str) -> str:
        
            """Replaces any consecutive whitespace characters in a string with a single space.
        
            If the first or last character in the string is whitespace, it is removed.
        
            If the string consists entirely of whitespace characters, an empty string is returned.
        
            Args:
        
                s: The input string.
        
            """
        
            if not s.strip():
        
                return ""
        
            s = re.sub(r'\s+', ' ', s)
        
            if s[0] == ' ':
        
                s = s[1:]
        
            if s[-1] == ' ':
        
                s = s[:-1]
        
            return s

    def random_alphanumeric_string(self, length: int) -> str:
        
            """Generates a random string of a specified length, containing only alphanumeric characters.
        
        
        
            Args:
        
                length: The length of the random string to generate.
        
        
        
            Returns:
        
                A random string of the specified length, containing only alphanumeric characters.
        
            """
        
            random_characters = []
        
            for _ in range(length):
        
                random_characters.append(random.choice(string.ascii_letters + string.digits))
        
            return ''.join(random_characters)

    def chunked(self, string: str, chunk_size: int) -> List[str]:
        
            """Splits a string into chunks of a specified size.
        
        
        
            Args:
        
                string: The input string to be split.
        
                chunk_size: The size of each chunk.
        
        
        
            Returns:
        
                A list of strings, where each string is a chunk of the input string.
        
            """
        
            chunks = []
        
            current_chunk = ''
        
            count = 0
        
        
        
            for char in string:
        
                current_chunk += char
        
                count += 1
        
        
        
                if count == chunk_size:
        
                    chunks.append(current_chunk)
        
                    current_chunk = ''
        
                    count = 0
        
        
        
            if current_chunk:
        
                chunks.append(current_chunk)
        
        
        
            return chunks

