from math import ceil
from typing import List, Dict, Set, Union, Tuple, Any, Optional
import base64
import hashlib
import heapq
import json
import math
import numpy as np
import pickle
import random
import re
import string
import textwrap
import typing
import zlib

random.seed(42)

class TypeAndFormatConversion:
    def __init__(self):
        """初始化数据结构和集合管理类"""
        self.config = {}  # 初始化为空json

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, TypeAndFormatConversion):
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

    def maxSubarraySum(self, nums: List[int]) -> int:
        
            """Calculates the maximum sum of all non-empty sublists in a list of integers.
        
        
        
            Args:
        
                nums: A list of integers.
        
        
        
            Returns:
        
                The maximum sum of all non-empty sublists.
        
            """
        
            max_sum = nums[0]
        
            curr_max = nums[0]
        
            for num in nums[1:]:
        
                curr_max = max(num, curr_max + num)
        
                max_sum = max(max_sum, curr_max)
        
            return max_sum

    def convert_reversed(self, n: Union[int, float]) -> str:
        
            """Converts a positive integer `n` to its decimal representation as a string, starting from the least significant digit.
        
        
        
            Args:
        
                n: A positive integer.
        
        
        
            Returns:
        
                The decimal representation of `n` as a string, starting from the least significant digit.
        
            """
        
            output = ''
        
            while n > 0:
        
                digit = n % 10
        
                output += str(digit)
        
                n //= 10
        
            return output

    def calculate_elastic_modulus(self, E_Y: Union[int, float], v: Union[int, float]) -> Union[int, float]:
        
            """Calculates the elastic modulus of a material based on its Young's modulus and Poisson's ratio.
        
        
        
            Args:
        
                E_Y: The Young's modulus of the material.
        
                v: The Poisson's ratio of the material.
        
        
        
            Raises:
        
                ValueError: If the Poisson's ratio is outside the range [0, 1].
        
            """
        
            if not 0 <= v <= 1:
        
                raise ValueError("poisson ratio must be in range [0, 1]")
        
            return E_Y / (1 - v ** 2)

    def round_to_value(self, x: Union[int, float], y: Union[int, float], strategy: str) -> Union[int, float]:
        
            """Rounds a value to a specified value using a specified rounding strategy.
        
        
        
            Args:
        
                x: The value to be rounded.
        
                y: The value to round to.
        
                strategy: The rounding strategy to use. Can be either "ceil", "floor", or "nearest".
        
        
        
            Raises:
        
                ValueError: If the rounding strategy is invalid.
        
            """
        
            if strategy == "ceil":
        
                return y * (x // y + 1) if x % y != 0 else x
        
            elif strategy == "floor":
        
                return y * (x // y)
        
            elif strategy == "nearest":
        
                return y * round(x / y)
        
            else:
        
                raise ValueError("Invalid rounding strategy")

    def convert_nanosecond_to_microsecond(self, nanosecond: Union[int, float]) -> int:
        
            """Converts a nanosecond duration to microseconds rounded down to the nearest integer.
        
            Args:
        
                nanosecond: The duration in nanoseconds.
        
            """
        
            microseconds = nanosecond // 1000
        
            return microseconds

    def duration_to_string(self, duration: Union[int, float]) -> str:
        
            """Converts a time duration in seconds to a string of the form "HH:MM:SS".
        
            Args:
        
                duration: A positive integer or float representing a duration in seconds.
        
            Raises:
        
                ValueError: If the input is negative or 0.
        
            """
        
            if duration <= 0:
        
                raise ValueError("Duration must be positive")
        
        
        
            hours = duration // 3600  # Compute hours
        
            minutes = (duration % 3600) // 60  # Compute minutes
        
            seconds = duration % 60  # Compute seconds
        
            return f"{hours:02}:{minutes:02}:{seconds:02}"

    def convert_to_HHMMSS(self, t: Union[int, float]) -> str:
        
            """Converts a non-negative integer or float `t` representing a duration in seconds into a string with the format `HH:MM:SS`, where `HH` means hours, `MM` means minutes, and `SS` means seconds.
        
        
        
            Args:
        
                t: The duration in seconds.
        
        
        
            Returns:
        
                A string with the format `HH:MM:SS`.
        
            """
        
            hours = t // 3600
        
            minutes = (t % 3600) // 60
        
            seconds = (t % 3600) % 60
        
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def convert_string_to_charmap(self, string: str) -> str:
        
            """
        
            Converts a string into a list of characters using the `charmap` encoding.
        
        
        
            Args:
        
                string: The input string to be converted.
        
        
        
            Returns:
        
                The input string converted into a list of characters using the `charmap` encoding.
        
            """
        
            charmap = string.maketrans(string, string)
        
            return string.translate(charmap)

    def convert_bin_to_dec(self, binary_string: Union[str, bytes]) -> int:
        
            """Converts an 8-bit binary string to a decimal integer.
        
        
        
            Args:
        
                binary_string: The binary string to convert.
        
        
        
            Raises:
        
                ValueError: If the binary string contains any characters other than '0' and '1'.
        
            """
        
            if any(char not in '01' for char in binary_string):
        
                raise ValueError("Not a binary string")
        
        
        
            decimal_int = 0
        
            for i, char in enumerate(reversed(binary_string)):
        
                decimal_int += int(char) * (2 ** i)
        
        
        
            return decimal_int

    def almost_equal(self, number1: Union[int, float], number2: Union[int, float], tolerance: float) -> bool:
        
            """Compares two numbers for almost equality, taking a tolerance parameter for the comparison.
        
            Args:
        
                number1: The first number to compare.
        
                number2: The second number to compare.
        
                tolerance: The maximum difference between the two numbers for them to be considered almost equal.
        
            """
        
            return abs(number1 - number2) <= tolerance

    def scale_temperature_C_to_F(self, C: Union[int, float]) -> str:
        
            """Converts a temperature in degrees Celsius to degrees Fahrenheit.
        
        
        
            Args:
        
                C: A float representing a temperature in Celsius.
        
        
        
            Returns:
        
                A string representing the temperature in Fahrenheit with two decimal places of precision.
        
        
        
            Raises:
        
                TypeError: If the input is not a number.
        
            """
        
            if not isinstance(C, (int, float)):
        
                raise TypeError("Input must be a number")
        
            F = C * 9 / 5 + 32
        
            return f"{F:.2f}"

    def compute_md5(self, string: str) -> str:
        
            """Computes the MD5 digest of a given string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                A 32-character hex-encoded message digest.
        
            """
        
            hash_obj = hashlib.md5()
        
            hash_obj.update(string.encode('utf-8'))
        
            return hash_obj.hexdigest()

    def round_to_ceiling(self, number: Union[int, float]) -> int:
        
            """Rounds a number to the nearest whole number, but always up.
        
        
        
            Args:
        
                number: The number to round.
        
        
        
            Returns:
        
                The nearest whole number that is greater than or equal to the given number.
        
            """
        
            return ceil(number)

    def multiply_without_star(self, a: Union[int, float], b: int) -> Union[int, float]:
        
            """Multiplies two numbers without using the `*` operator.
        
        
        
            Args:
        
                a: The first number to multiply.
        
                b: The second number to multiply.
        
            """
        
            product = 0
        
            for _ in range(b):
        
                product += a
        
            return product

    def construct_service_name(self, cluster_name: str, service_id: str) -> str:
        
            """Constructs a service name given a cluster_name and service_id.
        
            The function returns a string with the format cluster_name.service_id.instance_id,
        
            where instance_id is a random integer between 0 and 2048.
        
            Args:
        
                cluster_name: The name of the cluster.
        
                service_id: The id of the service.
        
            """
        
            instance_id = random.randint(0, 2048)
        
            return f"{cluster_name}.{service_id}.{instance_id}"

    def convert_to_url_slug(self, text: str) -> str:
        
            """Converts a string to a URL slug by replacing spaces with hyphens and removing any characters that are not valid in a URL slug.
        
        
        
            Args:
        
                text: The input string to convert to a URL slug.
        
        
        
            Returns:
        
                The input string converted to a URL slug.
        
            """
        
            slug = text.replace(' ', '-')
        
            slug = re.sub(r'[^A-Za-z0-9\-]+', '', slug)
        
            return slug

    def percentage_to_decimal(self, percentage: Union[int, float]) -> float:
        
            """Converts a percentage to a decimal.
        
        
        
            Args:
        
                percentage: A float or integer representing a percentage.
        
        
        
            Returns:
        
                A float representing the value in decimal form.
        
            """
        
            return float(percentage) / 100.0

    def multiply_by_2(self, x: Union[int, float]) -> Union[int, float]:
        
            """Multiplies the input by 2.
        
            Args:
        
                x: The input value.
        
            """
        
            return x * 2

    def convert_positive_int_to_binary_string(self, number: Union[int, float]) -> str:
        
            """Converts a positive integer to a binary string representation.
        
        
        
            Args:
        
                number: The input number.
        
        
        
            Raises:
        
                ValueError: If the input number is negative.
        
            """
        
            if number < 0:
        
                raise ValueError("The input number must be positive.")
        
            return bin(int(number))[2:]  # Strip the "0b" prefix

    def serialize_base64_pickle_zlib(self, data: dict) -> str:
        
            """Serializes arbitrary data into a URL-safe string using base64, pickle, and zlib.
        
        
        
            Args:
        
                data: The data to be serialized.
        
        
        
            Returns:
        
                A URL-safe string containing the serialized data.
        
            """
        
            byte_string = pickle.dumps(data)
        
            compressed_string = zlib.compress(byte_string)
        
            base64_string = base64.urlsafe_b64encode(compressed_string).decode('utf-8')
        
            return base64_string

    def kmers(self, dna_string: str, k: int) -> List[str]:
        
            """Generates all possible k-mers of a given length k from a DNA string.
        
        
        
            Args:
        
                dna_string: The DNA string to generate k-mers from.
        
                k: The length of the k-mers to generate.
        
        
        
            Returns:
        
                A list of k-mers.
        
            """
        
            k_mers = []
        
            for i in range(len(dna_string) - k + 1):
        
                k_mers.append(dna_string[i:i+k])
        
            return k_mers

    def convert_lists(self, input_list: List[List[int]]) -> List[int]:
        
            """Converts a list of lists into a flat list.
        
        
        
            Args:
        
                input_list: A list of lists.
        
        
        
            Returns:
        
                A flat list containing all the elements from the input list of lists.
        
            """
        
            return [element for sublist in input_list for element in sublist]

    def convert_radian_to_degree(self, radian: float) -> float:
        
            """Converts radians to degrees.
        
        
        
            Args:
        
                radian: The value in radians to be converted to degrees.
        
            """
        
            degree = radian * 180 / math.pi
        
            return degree

    def type_checker(self, arg: Union[bool, int, str, None]) -> str:
        
            """Determines the type of the input argument.
        
        
        
            Args:
        
                arg: The input argument to check the type of.
        
        
        
            Returns:
        
                A string indicating the type of the input argument.
        
            """
        
            if arg is None:
        
                return "None"
        
            elif arg is True or arg is False:
        
                return "boolean"
        
            elif isinstance(arg, int):
        
                return "integer"
        
            elif isinstance(arg, str):
        
                return "string"
        
            else:
        
                return "unknown"

    def gid2name(self, gid: int) -> Union[str, None]:
        
            """Converts a numeric group ID to its corresponding group name.
        
            If the group ID is not found, then the function returns the group ID as a string.
        
            Also, handles any potential `KeyError` exceptions gracefully and returns `None` in that case.
        
            Args:
        
                gid: The numeric group ID.
        
            """
        
            try:
                import grp
        
                group_info = grp.getgrgid(gid)
        
                return group_info.gr_name
            except ImportError:

                return str(gid)
        
            except KeyError:
        
                return str(gid)

    def string_to_md5(self, string: str) -> str:
        
            """Converts a given string into its MD5 hash and returns the result as a lowercase hex string.
        
        
        
            Args:
        
                string: The input string to be converted into its MD5 hash.
        
        
        
            Returns:
        
                The MD5 hash of the input string as a lowercase hex string.
        
            """
        
            hash_obj = hashlib.md5(string.encode('utf-8'))
        
            md5_hash = hash_obj.hexdigest()
        
            return md5_hash

    def largest_element_in_heap(self, heap: List[int]) -> int:
        
            """Returns the largest element in a heap.
        
        
        
            Args:
        
                heap: A list representing a heap.
        
        
        
            Returns:
        
                The largest element in the heap.
        
            """
        
            return heapq.nlargest(1, heap)[0]

    def convert_decibel_to_linear(self, x_decibel: Union[int, float]) -> float:
        
            """
        
            Converts a decibel value to a linear value.
        
        
        
            Args:
        
                x_decibel: The decibel value to convert.
        
        
        
            Returns:
        
                The linear value.
        
            """
        
            x_linear = 10 ** (x_decibel / 20)
        
            return x_linear

    def convert_arch(self, arch: str) -> Union[str, None]:
        
            """Converts the processor architecture to the equivalent Debian package (DPKG) architecture.
        
        
        
            Args:
        
                arch: The processor architecture.
        
        
        
            Returns:
        
                The corresponding DPKG architecture string. If no mapping exists, the original `arch` string is returned.
        
            """
            dpkg_architectures: Dict[str, str] = {

                'i386': 'i386',

                'amd64': 'amd64',

                'armel': 'armel',

                'armhf': 'armhf',

                'arm64': 'arm64',

                'ppc64el': 'ppc64el',

                's390x': 's390x',

                'riscv64': 'riscv64'

            }
        
            return dpkg_architectures.get(arch, arch)

    def ends_with_suffix(self, string: str, suffix: str) -> bool:
        
            """Checks whether a string ends with a specified suffix.
        
        
        
            Args:
        
                string: The input string.
        
                suffix: The suffix to check.
        
        
        
            Returns:
        
                A boolean value indicating whether the input string ends with the specified suffix.
        
            """
        
            if not string:
        
                return False
        
            return string.endswith(suffix)

    def add_two_integers(self, a: int, b: int) -> int:
        
            """Adds two integers and returns their sum.
        
        
        
            Args:
        
                a: The first integer.
        
                b: The second integer.
        
        
        
            Returns:
        
                The sum of the two integers.
        
            """
        
            return a + b

    def convert_length_meters_to_feet(self, meters: float) -> float:
        
            """Converts a length from meters to feet.
        
        
        
            Args:
        
                meters: The length in meters.
        
        
        
            Returns:
        
                The equivalent length in feet, rounded to two decimal places.
        
                Returns None if the input length is less than 0.
        
            """
        
            if meters < 0:
        
                return None
        
        
        
            feet = meters * 3.28084
        
            return round(feet, 2)

    def map_boolean_to_binary_representation(self, boolean_value: Union[int, bool]) -> bool:
        
            """Maps a boolean value to a value based on the binary representation of the boolean.
        
        
        
            Args:
        
                boolean_value: The boolean value to be mapped.
        
        
        
            Returns:
        
                The mapped value.
        
            """
        
            return [False, True][boolean_value]

    def boolean_to_string(self, value: Union[bool, type(None)]) -> str:
        
            """Converts a boolean value or NoneType object to its corresponding string representation.
        
        
        
            Args:
        
                value: The boolean value or NoneType object to convert.
        
        
        
            Returns:
        
                The string representation of the input value.
        
            """
        
            return "true" if value is True else ("false" if value is False else "null")

    def count_frequencies(self, string: str) -> Dict[str, int]:
        
            """Counts the frequencies of each character in a string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                A dictionary with keys being the characters and values being frequencies.
        
            """
        
            frequency_dict = {}
        
        
        
            for char in string:
        
                if char not in frequency_dict:
        
                    frequency_dict[char] = 1
        
                else:
        
                    frequency_dict[char] += 1
        
        
        
            return frequency_dict

    def generate_char(self, ) -> str:
        
            """Generates a random character from a list of lowercase letters and numbers.
        
        
        
            Args:
        
                None
        
        
        
            Returns:
        
                A random character from the list of lowercase letters and numbers.
        
            """
            lowercase_letters = string.ascii_lowercase

            numbers = string.digits

            all_characters = lowercase_letters + numbers
        
            return random.choice(all_characters)

    def convert_lossy(self, a: str, b: str) -> str:
        
            """
        
            Converts `a` to a string, replacing any non-numeric characters with `b`.
        
            Args:
        
                a: The input string to be converted.
        
                b: The character to replace non-numeric characters in `a`.
        
            """
        
            assert isinstance(b, str), "b must be a string"
        
            result = ""
        
            for c in a:
        
                if c.isdigit():
        
                    result += c
        
                else:
        
                    result += b
        
            return result

    def round_to_specific_precision(self, number: float, precision: int) -> str:
        
            """Rounds a floating-point number to a specific precision.
        
        
        
            Args:
        
                number: The floating-point number to round.
        
                precision: The desired precision.
        
            """
        
            return str(round(number, precision))

    def remove_aeiou(self, s: str) -> str:
        
            """Removes all characters in the input string that appear in the string "aeiouAEIOU".
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                A new string with all characters in `s` that appear in the string "aeiouAEIOU" removed.
        
                If the input string contains only characters in this list, the function returns an empty string.
        
            """
        
            valid_chars: Set[str] = set("aeiouAEIOU")
        
            return "".join(c for c in s if c not in valid_chars)

    def string_to_utf8_hex(self, s: Union[str, bytes]) -> str:
        
            """Converts a string `s` to a UTF-8 encoded byte array and then converts the bytes into their hexadecimal representation, returning a string.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                The hexadecimal representation of the UTF-8 encoded byte array.
        
            """
        
            return s.encode('utf-8').hex()

    def replace_substring_regex(self, string: str, regex: str, replacement: str, count: int = 0) -> str:
        
            """Replaces a substring in a string with a new substring, where the substring to be replaced is a regular expression.
        
        
        
            Args:
        
                string: The original string.
        
                regex: The regular expression to be replaced.
        
                replacement: The new substring to replace with.
        
                count: The number of replacements to perform. Default is 0, which means all matches will be replaced.
        
            """
        
            return re.sub(regex, replacement, string, count=count)

    def fix_tex_maths(self, text: str) -> str:
        
            """
        
            Fixes TeX maths expressions in a given string by removing leading and trailing spaces.
        
        
        
            Args:
        
                text: The input string containing TeX maths expressions.
        
        
        
            Returns:
        
                The input string with all TeX maths expressions fixed.
        
            """
        
            math_pattern = re.compile(r'\$(.*?)\$')
        
            def fix_math(match):
        
                inner_math = match.group(1).strip()
        
                return f'${inner_math}$'
        
            return math_pattern.sub(fix_math, text)

    def convert_to_fixed_length_records(self, text: str, record_length: int) -> list[str]:
        
            """Converts the given text to fixed-length records by padding with spaces or truncating the text to fit the record length.
        
        
        
            Args:
        
                text: The input text to be converted.
        
                record_length: The length of each record.
        
            """
        
            wrapped_lines = textwrap.TextWrapper(width=record_length).wrap(text)
        
            return [line.ljust(record_length) for line in wrapped_lines]

    def convert_to_twos_complement(self, signed_int: Union[int, float]) -> int:
        
            """Converts a given decimal integer to its two's complement representation.
        
        
        
            Args:
        
                signed_int: The signed integer to be converted.
        
        
        
            Returns:
        
                The two's complement representation of the input as a signed integer.
        
            """
        
            binary_representation = bin(signed_int)
        
            negative = signed_int < 0
        
            max_twos_complement_value = 2**(len(binary_representation[2:]) - 1) - 1
        
            result = ~signed_int + 1
        
            if result > max_twos_complement_value:
        
                result -= 2 * max_twos_complement_value
        
            return result

    def ascii_to_text(self, ascii_codes: List[int]) -> str:
        
            """Converts a list of ascii executable_functions to the corresponding text.
        
        
        
            Args:
        
                ascii_codes: A list of ascii executable_functions.
        
        
        
            Returns:
        
                The corresponding text.
        
            """
        
            return ''.join(chr(code) for code in ascii_codes)

    def count_kmp(self, s: str) -> int:
        
            """Counts the number of non-overlapping instances of the string "KMP" in the input string `s`.
        
        
        
            Args:
        
                s: The input string to search for instances of "KMP".
        
        
        
            Returns:
        
                The count of non-overlapping instances of "KMP" in `s`.
        
            """
        
            return len(re.findall('KMP', s))

    def die_roll(self, ) -> int:
        
            """
        
            Simulates a die roll and returns the resulting number.
        
            Args:
        
                None
        
            """
        
            number = random.randint(1, 6)
        
        
        
            if number <= 4:
        
                return 1
        
            else:
        
                return 2

    def convert_to_hms(self, seconds: int) -> Tuple[int, int, int]:
        
            """Converts seconds to hours, minutes, and seconds.
        
            Args:
        
                seconds: The number of seconds to convert.
        
            Returns:
        
                A tuple of the form (hours, minutes, seconds).
        
            """
        
            hours = seconds // 3600
        
            minutes = (seconds % 3600) // 60
        
            seconds = (seconds % 3600) % 60
        
            return hours, minutes, seconds

    def find_max_of_two_numbers(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        
            """Finds the maximum of two numbers.
        
            Args:
        
                a: The first number.
        
                b: The second number.
        
            """
        
            return max(a, b)

    def convert_to_roman_numeral(self, number: int) -> str:
        
            """Converts an integer to a Roman numeral string.
        
        
        
            Args:
        
                number: The integer to be converted.
        
        
        
            Returns:
        
                The Roman numeral string representation of the input integer.
        
            """
        
            symbols: Tuple[Tuple[str, int], ...] = (('M', 1000), ('CM', 900), ('D', 500), ('CD', 400), ('C', 100), ('XC', 90), ('L', 50), ('XL', 40), ('X', 10), ('IX', 9), ('V', 5), ('IV', 4), ('I', 1))
        
            result: str = ''
        
            current: int = number
        
            for symbol, value in symbols:
        
                while current >= value:
        
                    result += symbol
        
                    current -= value
        
            return result

    def special_formula(self, x: float, y: float) -> float:
        
            """Calculates the value of the special formula P(x, y) = arctan(x / y).
        
        
        
            Args:
        
                x: The numerator of the fraction.
        
                y: The denominator of the fraction.
        
        
        
            Returns:
        
                The value of P(x, y).
        
            """
        
            p = math.atan(x / y)
        
            return p

    def midi_to_piano(self, midi_note: Union[int, float]) -> int:
        
            """Converts a MIDI note number to a piano key number.
        
            Args:
        
                midi_note: The MIDI note number.
        
            """
        
            return int(midi_note) - 21

    def compute_area(self, width: float, height: float) -> float:
        
            """Computes the area of a rectangle given its width and height.
        
        
        
            Args:
        
                width: The width of the rectangle.
        
                height: The height of the rectangle.
        
        
        
            Returns:
        
                The area of the rectangle.
        
            """
        
            return width * height

    def round_to_multiple(self, number: Union[int, float], multiple: Union[int, float]) -> Union[int, float]:
        
            """Rounds up a given number to the nearest multiple of another number.
        
        
        
            Args:
        
                number: The number to round up.
        
                multiple: The multiple to round up to.
        
            """
        
            if multiple < 0:
        
                return -1 * ceil(abs(number) / abs(multiple)) * abs(multiple)
        
            return ceil(number / multiple) * multiple

    def transform_to_tsv(self, csv_string: str) -> str:
        
            """Transforms a string of comma-separated values into a string of tab-separated values.
        
            Args:
        
                csv_string: A string of comma-separated values.
        
            """
        
            rows: List[str] = csv_string.splitlines()
        
            columns: List[List[str]] = [row.split(',') for row in rows]
        
            transformed_rows: List[str] = ['\t'.join(row) for row in columns]
        
            transformed_string: str = '\n'.join(transformed_rows)
        
            return transformed_string

    def extract_nested_data(self, input_string: str) -> Dict[str, List[str]]:
        
            """Extracts a nested data structure from a given string.
        
        
        
            Args:
        
                input_string: The input string to extract the data from.
        
        
        
            Returns:
        
                A dictionary containing the extracted data.
        
            """
        
            result = {}
        
            if len(input_string) == 0:  # Check if the string is empty
        
                return result
        
            elif len(input_string) == 1:  # Check if the string contains only a single character
        
                result[input_string] = []
        
                return result
        
            else:  # The string contains at least two characters
        
                result[input_string[0]] = []
        
                result[input_string[-1]] = []
        
                result[input_string[0]] = [char for char in input_string[1:-1]]
        
                return result

    def polygon(self, r: int, n: int) -> float:
        
            """Calculates the side length of a regular polygon inscribed in a circle.
        
        
        
            Args:
        
                r: The radius of the circle.
        
                n: The number of sides of the polygon.
        
        
        
            Raises:
        
                ValueError: If the number of sides is less than 3.
        
            """
        
            if n < 3:
        
                raise ValueError("The number of sides must be at least 3.")
        
            return (2 * math.pi * r) / n

    def extract_step_components(self, input_string: str) -> Dict[str, str]:
        
            """Extracts the components of a step name from a string.
        
        
        
            The input string should be in the format "user.stepname.parameter".
        
            The function returns a dictionary with the keys "user", "step", and
        
            "parameter" and the corresponding values.
        
        
        
            Args:
        
                input_string: The input string in the format "user.stepname.parameter".
        
        
        
            Returns:
        
                A dictionary with the keys "user", "step", and "parameter" and the
        
                corresponding values.
        
            """
        
            user, step, parameter = input_string.split('.')
        
            return {'user': user, 'step': step, 'parameter': parameter}

    def python_to_json(self, obj: object) -> str:
        
            """Convert a Python object to a JSON string.
        
        
        
            Args:
        
                obj: A Python object to convert.
        
            """
        
            try:
        
                return json.dumps(obj)
        
            except Exception as e:
        
                raise TypeError(f"Could not convert object to JSON: {e}")

    def convert_binary_to_integer(self, binary_string: str) -> int:
        
            """Converts a binary string to an integer.
        
            Args:
        
                binary_string: The binary string to convert.
        
            """
        
            return int(binary_string, 2)

    def is_square_root(self, n: int, m: int) -> bool:
        
            """Checks if m is a perfect square of n.
        
        
        
            Args:
        
                n: A positive integer.
        
                m: A positive integer.
        
        
        
            Returns:
        
                A boolean value indicating whether m is a perfect square of n.
        
            """
        
            if m % n != 0:
        
                return False
        
        
        
            quotient = m // n
        
            # 检查商是否为完全平方数
            sqrt_quotient = int(quotient ** 0.5)
            return sqrt_quotient * sqrt_quotient == quotient

    def calculate_stack_name(self, stack_path: str) -> str:
        
            """Calculates the name of the stack from the given stack path.
        
        
        
            Args:
        
                stack_path: The path to a CloudFormation stack, which is in the format of
        
                    'stack_project_name/stack_name' or just 'stack_name'.
        
        
        
            Raises:
        
                ValueError: If the argument does not follow the expected format.
        
            """
        
            parts: List[str] = stack_path.split('/')
        
            if len(parts) == 1:
        
                stack_name: str = parts[0]
        
            elif len(parts) == 2:
        
                stack_name: str = parts[1]
        
            else:
        
                raise ValueError("Invalid stack path: expected format is 'stack_project_name/stack_name'")
        
            return stack_name

    def replace_first_star(self, s1: str, s2: str) -> str:
        
            """Replaces the first occurrence of a `*` in `s1` with `s2`.
        
            Args:
        
                s1: The input string.
        
                s2: The string to replace the first `*` with.
        
            """
        
            for i, c in enumerate(s1):
        
                if c == "*":
        
                    return s1[:i] + s2 + s1[i + 1:]
        
            return s1

    def str_to_unicode(self, s: str) -> List[int]:
        
            """Converts a string to a sequence of integers, where each integer represents a character's Unicode value.
        
            The conversion supports both ASCII and Unicode characters. For Unicode characters, they are encoded to UTF-8 before calculating their Unicode values.
        
            Args:
        
                s: The input string.
        
            Returns:
        
                A list of integers representing the Unicode values of the characters in the input string.
        
            """
        
            result = []
        
            for c in s:
        
                if ord(c) > 127:
        
                    c = c.encode('utf-8')
        
                result.append(ord(c))
        
            return result

    def convert_to_mmhg(self, pressure_in_psi: Union[int, float]) -> float:
        
            """Converts a given pressure value in psi (pounds per square inch) to millimeters of mercury (mmHg).
        
            Args:
        
                pressure_in_psi: The pressure value in psi.
        
            """
        
            pressure_in_mmhg = round(pressure_in_psi * 51.715, 1)
        
            return pressure_in_mmhg

    def calculate_area(self, width: Union[int, None], length: Union[int, None]) -> int:
        
            """Calculates the area based on the width and length.
        
            Args:
        
                width: The width of the area.
        
                length: The length of the area.
        
            """
        
            if width is None and length is None:
        
                return 0
        
            if not isinstance(width, int) or not isinstance(length, int):
        
                raise Exception('One or more arguments are not integers')
        
            if width < 0 or length < 0:
        
                raise Exception('One or more arguments are negative')
        
            return width * length

    def int_to_rgba(self, value: int) -> List[int]:
        
            """Converts an integer value to the corresponding RGBA (red, green, blue, alpha) color components.
        
        
        
            Args:
        
                value: A positive integer representing the color value.
        
        
        
            Returns:
        
                A list of four integers representing the RGBA color components.
        
            """
        
            value = value & 0xFFFFFFFF
        
            b = value & 0xFF
        
            g = (value >> 8) & 0xFF
        
            r = (value >> 16) & 0xFF
        
            a = (value >> 24) & 0xFF
        
            rgba = [r, g, b, a]
        
        
        
            return rgba

    def scale_to_zero_mean_and_unit_variance(self, x: List[float]) -> List[float]:
        
            """Scales a list of numbers to have zero mean and unit variance.
        
        
        
            Args:
        
                x: The list of numbers to scale.
        
        
        
            Raises:
        
                ValueError: If the input is not a list.
        
            """
        
            if not isinstance(x, list):
        
                raise ValueError("Input must be a list")
        
            try:
        
                mu = sum(x) / len(x)
        
                sigma = (sum([(xi - mu)**2 for xi in x]) / len(x))**(1/2)
        
            except ZeroDivisionError:  # If the list is empty
        
                return []
        
            return [(xi - mu) / sigma for xi in x]

    def product_of_vectors(self, vector1: List[float], vector2: List[float]) -> float:
        
            """Computes the product of two vectors.
        
        
        
            Args:
        
                vector1: The first vector.
        
                vector2: The second vector.
        
        
        
            Returns:
        
                The product of the two vectors.
        
            """
        
            assert len(vector1) == len(vector2), "Vector lengths must be equal"
        
            product = 0
        
            for i in range(len(vector1)):
        
                product += vector1[i] * vector2[i]
        
            return product

    def grid_location_to_index(self, x: int, y: int) -> int:
        
            """Converts a 2D location on a 10 x 10 grid to a 1D index.
        
        
        
            The resulting index ranges from 0 to 99. The 1D index represents the x and y
        
            coordinates of the 2D location, where x is the horizontal axis and y is the
        
            vertical axis.
        
        
        
            Args:
        
                x: The x coordinate of the location.
        
                y: The y coordinate of the location.
        
        
        
            Raises:
        
                ValueError: If the location is out of bounds.
        
            """
        
            if x < 0 or x >= 10 or y < 0 or y >= 10:
        
                raise ValueError("Location out of bounds")
        
        
        
            return y * 10 + x

    def normalise_coordinates(self, x: float, y: float) -> Tuple[float, float]:
        
            """Normalises the x and y coordinates of a 2D point.
        
        
        
            Args:
        
                x: The x-coordinate of the point.
        
                y: The y-coordinate of the point.
        
        
        
            Returns:
        
                The normalised x and y values.
        
            """
        
            total = x + y
        
            return x / total, y / total

    def convert_strings_to_integers(self, strings: List[str]) -> List[Union[int, None]]:
        
            """Converts a list of strings to a list of integers.
        
            If the conversion is not possible, the function returns None.
        
            Args:
        
                strings: A list of strings to be converted to integers.
        
            Returns:
        
                A list of integers or None.
        
            """
        
            integers = []
        
            for string in strings:
        
                try:
        
                    converted_integer = int(string, base=10)
        
                except ValueError:
        
                    converted_integer = None
        
                integers.append(converted_integer)
        
            return integers

    def harmonic_mean(self, nums: List[float]) -> float:
        
            """Computes the harmonic mean of a list of numbers.
        
        
        
            Args:
        
                nums: A list of numbers.
        
        
        
            Returns:
        
                The harmonic mean of the numbers in the list. If any number in the list is 0,
        
                the function returns `inf`.
        
            """
        
            if 0 in nums:
        
                return float("inf")
        
        
        
            total = 0
        
            for num in nums:
        
                total += 1 / num
        
        
        
            return len(nums) / total

    def add_suffix_to_filename(self, filename: Optional[str], suffix: str) -> Optional[str]:
        
            """Adds a suffix to a filename before the extension.
        
        
        
            Args:
        
                filename: The filename to add the suffix to.
        
                suffix: The suffix to add to the filename.
        
        
        
            Returns:
        
                The filename with the suffix added before the extension.
        
            """
        
            if filename is None or filename == '':
        
                return None
        
        
        
            before_dot, after_dot = filename.rsplit('.', 1) if '.' in filename else (filename, None)
        
        
        
            if after_dot is not None:
        
                return f"{before_dot}.{suffix}.{after_dot}"
        
            else:
        
                return f"{filename}.{suffix}"

    def align_left(self, s: str, length: Union[int, float]) -> str:
        
            """
        
            Aligns a string `s` to the left within a string of length `length`.
        
            If the original string is longer than `length`, it will be truncated from the right.
        
            If the original string is shorter than `length`, spaces will be added to the right.
        
        
        
            Args:
        
                s: The string to be aligned.
        
                length: The desired length of the string. Must be a nonnegative integer.
        
            """
        
            assert length >= 0, "Length must be nonnegative"
        
            return s[:length].ljust(length, ' ')

    def encode_32bit_int(self, value: Union[int, float]) -> bytearray:
        
            """Encodes a 32-bit unsigned integer value into a bytearray of 5 bytes.
        
            The first byte has the first 0-7 bits of the value, the second byte has the next 8-15 bits of the value,
        
            and so on. The last byte is the final 8 bits of the value.
        
            Args:
        
                value: The 32-bit unsigned integer value to be encoded.
        
            """
        
            byte_1 = value & 0xFF
        
            byte_2 = (value >> 8) & 0xFF
        
            byte_3 = (value >> 16) & 0xFF
        
            byte_4 = (value >> 24) & 0xFF
        
            byte_5 = (value >> 32) & 0xFF
        
            return bytearray([byte_1, byte_2, byte_3, byte_4, byte_5])

    def bytes_to_binary(self, byte_list: List[int]) -> str:
        
            """Converts a list of bytes into a string of bits.
        
        
        
            Each byte is converted into a string of 8 bits and concatenated together.
        
        
        
            Args:
        
                byte_list: A list of bytes to be converted into a string of bits.
        
        
        
            Returns:
        
                A string of bits representing the input byte list.
        
            """
        
            result = ""
        
            for byte in byte_list:
        
                result += format(byte, '08b')
        
            return result

    def kelvin_to_fahrenheit_celsius(self, temperature: float) -> Tuple[float, float]:
        
            """Converts a temperature in degrees Kelvin to degrees Fahrenheit and Celsius.
        
        
        
            Args:
        
                temperature: The temperature in Kelvin.
        
        
        
            Returns:
        
                A tuple of two values: the first one is the temperature in degrees Fahrenheit,
        
                and the second one is the temperature in degrees Celsius.
        
            """
        
            assert temperature > 0, "Temperature must be greater than 0 Kelvin"
        
            fahrenheit = (9/5) * (temperature - 273.15) + 32
        
            celsius = temperature - 273.15
        
            return fahrenheit, celsius

    def swap_left_right(self, lst: List[int]) -> List[int]:
        
            """Swaps the left and right halves of a list of integers.
        
        
        
            Args:
        
                lst: The list of integers.
        
        
        
            Returns:
        
                A new list with the left and right halves swapped.
        
            """
        
            n = len(lst)
        
            new_lst = [lst[n // 2 + i] if i < n // 2 else lst[i - n // 2] for i in range(n)]
        
            return new_lst

    def max_dist_from_x_axis(self, m: Union[float, str], b: float) -> float:
        
            """Calculates the maximum distance of any point on the line from the x-axis.
        
            Args:
        
                m: The slope of the line.
        
                b: The y-intercept of the line.
        
            """
        
            if m == float('inf'):
        
                return abs(b)
        
            else:
        
                x = -b / m
        
                return abs(x)

    def convert_metric_to_dbm(self, metric: float) -> float:
        
            """Converts a signal strength value from a given metric to dBm (decibel-milliwatts).
        
        
        
            Args:
        
                metric: The signal strength value in an arbitrary metric.
        
        
        
            Raises:
        
                AssertionError: If the metric is not a positive non-zero number.
        
            """
        
            assert metric > 0, "Metric must be a positive non-zero number"
        
            return 10 * math.log10(metric)

    def is_all_even(self, numbers: List[int]) -> bool:
        
            """
        
            Returns `True` if all elements in `numbers` are even, and `False` otherwise.
        
        
        
            Args:
        
                numbers: A list of integers.
        
        
        
            Returns:
        
                `True` if all elements in `numbers` are even, and `False` otherwise.
        
        
        
            Examples:
        
                >>> is_all_even([2, 4, 6])
        
                True
        
                >>> is_all_even([1, 2, 3, 4])
        
                False
        
                >>> is_all_even([])
        
                True
        
                >>> is_all_even([3, 5, 7])
        
                False
        
            """
        
            return all(number % 2 == 0 for number in numbers)

    def convert_bits(self, n: int) -> List[int]:
        
            """Converts an integer to a list of bits using a bit mask and a left shift operation.
        
        
        
            Args:
        
                n: A non-negative integer.
        
        
        
            Returns:
        
                A list of bits.
        
            """
        
            mask = 1
        
            bit_list = []
        
        
        
            while mask <= n:
        
                bit_list.append(mask & n)
        
                mask <<= 1
        
        
        
            return bit_list

    def generate_numpy_boilerplate(self, name: str, dtype: np.dtype, shape: tuple) -> str:
        
            """Generates a boilerplate numpy code snippet for a given variable name, data type, and shape (dimensions).
        
        
        
            Args:
        
                name: The name of the variable.
        
                dtype: The data type of the variable.
        
                shape: The shape (dimensions) of the variable.
        
            """
        
            code = f"import numpy as np\n{name} = np.ndarray(shape={shape}, dtype={dtype})"
        
        
        
            return code

    def convert_seconds_to_formatted_string(self, seconds: Union[int, float]) -> str:
        
            """Converts a number of seconds into a formatted string of the form `HH:MM:SS`.
        
        
        
            The function pads the hours, minutes, and seconds with leading zeros if necessary
        
            to ensure the resulting string has exactly two digits per field.
        
        
        
            Args:
        
                seconds: The number of seconds to convert.
        
        
        
            Returns:
        
                A formatted string of the form `HH:MM:SS`.
        
            """
        
            hours = seconds // 3600
        
            minutes = (seconds % 3600) // 60
        
            seconds = seconds % 60
        
            return f'{hours:02}:{minutes:02}:{seconds:02}'

    def encode_ascii(self, s: str) -> str:
        
            """Encodes a string `s` into a string containing the ASCII values of each character in `s`.
        
        
        
            Args:
        
                s: The input string.
        
            """
        
            return ''.join(str(ord(c)) for c in s)

    def sentence_to_words(self, sentence: str) -> typing.List[str]:
        
            """Splits a string into a list of words, removing any punctuation marks.
        
        
        
            Args:
        
                sentence: The input string to be split into words.
        
        
        
            Returns:
        
                A list of strings, where each string corresponds to a word in the original string.
        
            """
        
            words = sentence.split()  # Split the sentence into a list of words
        
            words = [re.sub(r'[^\w\s]', '', word) for word in words]  # Remove punctuation marks
        
            return words

    def is_alphabetically_sorted(self, list_of_strings: List[str]) -> bool:
        
            """Checks if a list of strings is sorted in alphabetical order.
        
            Args:
        
                list_of_strings: A list of strings to check.
        
            Returns:
        
                True if the list is sorted in ascending order, False otherwise.
        
            """
        
            return sorted(list_of_strings) == list_of_strings

    def camel_to_snake(self, text: str) -> str:
        
            """Converts a string from camelCase to snake_case.
        
        
        
            The function handles special cases to preserve acronyms and numbers.
        
            It can also handle cases where the string contains multiple consecutive
        
            capital letters.
        
        
        
            Args:
        
                text: The input string in camelCase.
        
        
        
            Returns:
        
                The input string converted to snake_case.
        
            """
        
            pattern = re.compile(r"([a-z0-9])([A-Z])")
        
            def replace(match: re.Match) -> str:
        
                return match.group(1) + "_" + match.group(2).lower()
        
        
        
            return pattern.sub(replace, text)

    def replace_dogs_with_cats(self, input_string: str) -> str:
        
            """Replaces all instances of the word 'dog' with 'cat' in the input string.
        
            If the word is followed by 's' (e.g. 'dogs'), it is replaced by 'cats'.
        
            Args:
        
                input_string: The input string.
        
            Returns:
        
                A new string with all instances of 'dog' replaced by 'cat'.
        
            """
        
            if input_string.startswith("dogs"):
        
                new_string = input_string.replace("dogs", "cats")
        
            else:
        
                new_string = input_string.replace("dog", "cat")
        
            return new_string

    def round_to_bin_edge(self, value: float, bin_edges: List[float]) -> float:
        
            """Rounds a value to the nearest bin edge.
        
        
        
            Args:
        
                value: The value to round.
        
                bin_edges: A list of bin edges.
        
            """
        
            bin_edges = [float('-inf')] + bin_edges + [float('inf')]
        
            for idx in range(len(bin_edges) - 1):
        
                if bin_edges[idx] <= value < bin_edges[idx + 1]:
        
                    return bin_edges[idx]

    def bit_length(self, n: Union[int, float]) -> int:
        
            """Calculates the number of bits required to represent an integer in binary.
        
            Args:
        
                n: The integer to calculate the bit length for.
        
            """
        
            if n == 0:
        
                return 0
        
            if n < 0:
        
                n = -(n + 1)  # find two's complement
        
                negative = True
        
            else:
        
                negative = False
        
            bits = 0
        
            while n > 0:
        
                bits += 1
        
                n >>= 1  # shift right by 1 bit
        
            if negative:
        
                bits += 1  # add 1 bit for the sign
        
            return bits

