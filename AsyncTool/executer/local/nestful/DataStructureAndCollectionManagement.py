from dateutil import parser
from math import sqrt
from typing import List, AnyStr, Optional, Tuple, Union, Any, Dict
import json
import math
import random
import re
import typing
import unicodedata
import urllib.parse
import uuid

random.seed(42)

class DataStructureAndCollectionManagement:
    def __init__(self):
        """初始化数据结构和集合管理类"""
        self.config = {}  # 初始化为空json

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, DataStructureAndCollectionManagement):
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

    def find_kth_largest(self, nums: List[int], k: int) -> int:
        
            """Finds the kth largest element in a list of integers.
        
        
        
            Args:
        
                nums: A list of integers.
        
                k: A positive integer.
        
        
        
            Returns:
        
                The kth largest element in the list. If k is not valid, returns None.
        
            """
        
            if k <= 0 or k > len(nums):
        
                return None
        
            nums.sort(reverse=True)
        
            return nums[k - 1]

    def convert_to_float_or_string(self, input_string: str) -> Union[float, int, str]:
        
            """Converts a string to a float if possible, or returns the original string otherwise.
        
        
        
            Args:
        
                input_string: The input string to be converted.
        
        
        
            Returns:
        
                The converted float or the original string.
        
            """
        
            try:
        
                converted_float = float(input_string)
        
                if converted_float == round(converted_float):
        
                    return int(converted_float)
        
                return converted_float
        
            except ValueError:
        
                return input_string

    def to_integer_list(self, float_list: List[float]) -> List[int]:
        
            """Converts a list of numbers in float format to an equivalent list of integers.
        
            Args:
        
                float_list: A list of numbers in float format.
        
            Raises:
        
                Exception: If any element in the input list is not a valid float.
        
            """
        
            for element in float_list:
        
                if not isinstance(element, (int, float)) or element != element:
        
                    raise Exception("Invalid input: {} is not a valid float".format(element))
        
            return [int(element) for element in float_list]

    def count_elements_in_object(self, obj: Any) -> int:
        
            """Counts the total number of elements in an object that supports the `__getitem__` and `__len__` protocols.
        
            Args:
        
                obj: The object to count the elements in.
        
            """
        
            if hasattr(obj, "__len__"):
        
                return len(obj)
        
            elif hasattr(obj, "__getitem__"):
        
                total = 0
        
                index = 0
        
                while True:
        
                    try:
        
                        obj[index]
        
                        total += 1
        
                        index += 1
        
                    except IndexError:
        
                        break
        
                return total
        
            else:
        
                raise TypeError("Object does not support __getitem__ and __len__ protocols.")

    def get_simplified_fraction(self, numerator: int, denominator: int) -> str:
        
            """Simplifies a fraction and returns it as a string in the format "numerator/denominator".
        
        
        
            Args:
        
                numerator: The numerator of the fraction.
        
                denominator: The denominator of the fraction.
        
        
        
            Returns:
        
                The simplified fraction as a string in the format "numerator/denominator".
        
            """
        
            divisor = min(abs(numerator), abs(denominator))
        
            while divisor > 1:
        
                if numerator % divisor == 0 and denominator % divisor == 0:
        
                    break
        
                divisor -= 1
        
            numerator //= divisor
        
            denominator //= divisor
        
            sign = '-' if numerator * denominator < 0 else ''
        
        
        
            return f'{sign}{abs(numerator)}/{abs(denominator)}'

    def combine_characters(self, a: str, b: str) -> str:
        
            """Combines each character of two strings exactly once, inserting remaining characters at the end.
        
        
        
            Args:
        
                a: The first string.
        
                b: The second string.
        
        
        
            Returns:
        
                A new string that combines each character of the input strings exactly once.
        
            """
        
            result = ""
        
            for i in range(min(len(a), len(b))):
        
                result += a[i]
        
                result += b[i]
        
            if len(a) > len(b):
        
                result += a[len(b):]
        
            elif len(b) > len(a):
        
                result += b[len(a):]
        
        
        
            return result

    def flatten_nested_list(self, nested_list: List[Union[int, float, str, List]]) -> List:
        
            """Flattens a nested list into a single list containing all elements.
        
        
        
            Args:
        
                nested_list: A list containing nested lists.
        
        
        
            Raises:
        
                ValueError: If the input is not a list.
        
            """
        
            if not isinstance(nested_list, list):
        
                raise ValueError('Input must be a list')
        
            result = []
        
            for element in nested_list:
        
                if isinstance(element, list):
        
                    result.extend(self.flatten_nested_list(element))
        
                else:
        
                    result.append(element)
        
            return result

    def sum_or_average(self, numbers: List[float]) -> float:
        
            """Calculates the sum of the numbers in the list, but if the list contains an odd number of elements,
        
            the function returns the sum of the middle element and the average of the remaining elements.
        
        
        
            Args:
        
                numbers: A list of numbers.
        
        
        
            Returns:
        
                The sum of the numbers in the list or the sum of the middle element and the average of the remaining elements.
        
            """
        
            if len(numbers) % 2 == 1:  # If the list contains an odd number of elements
        
                middle_index = len(numbers) // 2
        
                middle_element = numbers[middle_index]
        
                remaining_elements = numbers[:middle_index] + numbers[middle_index + 1:]
        
                average = sum(remaining_elements) / len(remaining_elements)
        
                return middle_element + average
        
            else:
        
                return sum(numbers)  # If the list contains an even number of elements

    def flatten_extend(self, list_of_lists: List[List[int]]) -> List[int]:
        
            """Flattens a list of lists and returns a single list containing all the elements of the input list, in order.
        
        
        
            Args:
        
                list_of_lists: A list of lists.
        
        
        
            Returns:
        
                A single list containing all the elements of the input list, in order.
        
            """
        
            flattened_list = [element for sublist in list_of_lists for element in sublist]
        
            result_list = []
        
            for element in flattened_list:
        
                result_list.extend([element])
        
        
        
            return result_list

    def list_to_string_list(self, lst: List[Any]) -> Optional[List[str]]:
        
            """Converts a list of integers to a list of strings.
        
        
        
            Args:
        
                lst: The input list.
        
        
        
            Returns:
        
                A list of strings with each integer represented as a string.
        
                If the input list is empty, the function returns an empty list.
        
                The function handles any generic type and returns an optional value.
        
            """
        
            if not isinstance(lst, list):
        
                raise TypeError("Input must be a list.")
        
        
        
            result = []
        
            for item in lst:
        
                result.append(str(repr(item)))
        
        
        
            return result

    def in_place_sort(self, lst: List[int]) -> List[int]:
        
            """Sorts a list of integers in ascending order using an in-place sorting algorithm.
        
        
        
            The algorithm iterates through the list elements from the beginning to the end.
        
            For each element, it finds the smallest element among all the elements to its right.
        
            It then swaps the element with the smallest element found in the previous step.
        
        
        
            Args:
        
                lst: The list of integers to be sorted.
        
        
        
            Returns:
        
                The sorted list of integers.
        
            """
        
            for i in range(len(lst)):
        
                min_idx = i
        
                for j in range(i+1, len(lst)):
        
                    if lst[j] < lst[min_idx]:
        
                        min_idx = j
        
                lst[i], lst[min_idx] = lst[min_idx], lst[i]
        
            return lst

    def filter_array_elements(self, arr: List[int], min_value: int, max_value: int) -> List[int]:
        
            """Filters an array of integers to include only those elements that fall within a specified range.
        
        
        
            Args:
        
                arr: The input array of integers.
        
                min_value: The minimum value of the range.
        
                max_value: The maximum value of the range.
        
        
        
            Returns:
        
                A new array containing the filtered elements.
        
            """
        
            filtered_elements = []
        
            for element in arr:
        
                if min_value <= element <= max_value:
        
                    filtered_elements.append(element)
        
            return filtered_elements

    def create_tuple_list(self, original_list: List[int]) -> List[Tuple[int, int]]:
        
            """Creates a list of tuples from a given list, where each tuple contains the value and its index.
        
        
        
            Args:
        
                original_list: The list of values to create tuples from.
        
        
        
            Returns:
        
                A list of tuples, where each tuple contains the value and its index.
        
            """
        
            return [(value, index) for index, value in enumerate(original_list)]

    def count_ngrams(self, words: List[str], n: int) -> int:
        
            """Counts the number of unique N-grams in a given list of words.
        
        
        
            Args:
        
                words: A list of words.
        
                n: The desired N-gram length.
        
        
        
            Returns:
        
                The total number of unique N-grams.
        
            """
        
            ngrams = set()
        
            for i in range(len(words) - n + 1):
        
                ngrams.add(tuple(words[i:i+n]))
        
            return len(ngrams)

    def find_value_in_nested_dictionary(self, dict: Dict[str, Union[str, Dict[str, Any]]], value: str) -> Union[str, None]:
        
            """Finds the first key that contains `value` in its value in a nested dictionary.
        
        
        
            Args:
        
                dict: The dictionary to search.
        
                value: The value to search for.
        
        
        
            Returns:
        
                The first key that contains `value` in its value, or `None` if no key contains `value`.
        
            """
        
            return next((key for key, val in dict.items() if value in val), None)

    def generate_uuid_from_string(self, string: str) -> str:
        
            """
        
            Generates a UUID from a string.
        
        
        
            Args:
        
                string: The string to be converted to a UUID.
        
        
        
            Raises:
        
                ValueError: If the string is empty.
        
            """
        
            if not string:
        
                raise ValueError('String must not be empty')
        
        
        
            return str(uuid.uuid5(uuid.NAMESPACE_URL, string))

    def find_substrings(self, string: str, n: int) -> List[str]:
        
            """Returns all substrings of length `n` from a given input `string`.
        
        
        
            Args:
        
                string: The input string.
        
                n: The length of the substrings.
        
            """
        
            return [string[i:i+n] for i in range(len(string)-n+1)]

    def concatenate_with_commas(self, my_list: List[str]) -> str:
        
            """Concatenates all strings in a list into a single string, separated by commas and spaces.
        
        
        
            Args:
        
                my_list: A list of strings to be concatenated.
        
        
        
            Returns:
        
                A string with all the input strings concatenated, separated by commas and spaces.
        
            """
        
            result = ""
        
            for item in my_list:
        
                result += item + ", "
        
            result = result[:-2]  # Remove the last comma and space
        
        
        
            return result

    def skew_symmetric_matrix(self, vector: List[float]) -> List[List[float]]:
        
            """Creates a 3x3 skew-symmetric matrix from a 3D vector.
        
        
        
            A skew-symmetric matrix is a square matrix whose transpose equals its negative.
        
        
        
            Args:
        
                vector: A 3D vector represented as a list or tuple of 3 elements.
        
        
        
            Returns:
        
                A 3x3 skew-symmetric matrix represented as a list of lists.
        
            """
        
            matrix = [[0] * 3 for _ in range(3)]
        
        
        
            matrix[0][1] = -vector[2]
        
            matrix[0][2] = vector[1]
        
            matrix[1][0] = vector[2]
        
            matrix[1][2] = -vector[0]
        
            matrix[2][0] = -vector[1]
        
            matrix[2][1] = vector[0]
        
        
        
            return matrix

    def find_documented_method(self, obj: Any) -> str:
        
            """Finds the first documented method in the class hierarchy of a given object.
        
        
        
            Args:
        
                obj: The object to search for a documented method.
        
        
        
            Returns:
        
                The name of the first documented method found in the class hierarchy.
        
            """
        
            obj_class = obj.__class__
        
            if hasattr(obj_class, "__doc__") and obj_class.__doc__ is not None:
        
                for method in obj_class.__dict__.values():
        
                    if callable(method) and method.__doc__ is not None:
        
                        return method.__name__
        
            return self.find_documented_method(obj_class)

    def replace_consecutive_characters(self, input_string: str) -> str:
        
            """Replaces consecutive repeated characters in a string with a single instance of the character.
        
        
        
            Args:
        
                input_string: The input string.
        
        
        
            Returns:
        
                The modified string.
        
            """
        
            return re.sub(r'(.)\1+', r'\1', input_string)

    def retrieve_cyclic_elements(self, ls: List[int], limit: int) -> List[int]:
        
            """Retrieves elements from a list in a cyclic order.
        
        
        
            Args:
        
                ls: The list of numbers.
        
                limit: The number of elements to retrieve.
        
        
        
            Returns:
        
                A list of elements retrieved from `ls` in a cyclic order.
        
            """
        
            if not ls:
        
                return []
        
        
        
            cyclic_elements = []
        
            index = 0
        
        
        
            while len(cyclic_elements) < limit:
        
                cyclic_elements.append(ls[index])
        
                index = (index + 1) % len(ls)
        
        
        
            return cyclic_elements

    def extract_matrix_elements(self, matrix: List[List[int]]) -> List[int]:
        
            """Extracts all the elements from a homogeneous matrix and combines them into a single list.
        
            Args:
        
                matrix: A 2D list representing the matrix.
        
            Returns:
        
                A 1D list containing all the elements in the matrix.
        
            """
        
            extracted_elements = []
        
            for row in matrix:
        
                for element in row:
        
                    extracted_elements.append(element)
        
            return extracted_elements

    def split_into_parts(self, lst: List[int]) -> tuple:
        
            """Splits a list into two parts with equal length, but the first part may be longer than the second part by one element.
        
            The function maintains the order of the elements in the original list.
        
            Args:
        
                lst: The list to be split.
        
            Returns:
        
                A tuple containing the two parts of the list.
        
            """
        
            mid = len(lst) // 2
        
            first_part = lst[:mid + 1]
        
            second_part = lst[mid + 1:]
        
            return first_part, second_part

    def square_root_list(self, numbers: List[int]) -> List[float]:
        
            """Calculates the square root of each integer in a list.
        
        
        
            Args:
        
                numbers: A list of integers.
        
        
        
            Returns:
        
                A list of the square root of each integer in the input list.
        
            """
        
            return [math.sqrt(n) for n in numbers]

    def disjoint(self, list1: List[int], list2: List[int]) -> bool:
        
            """Checks if two lists are disjoint (contain no common elements).
        
        
        
            Args:
        
                list1: The first list.
        
                list2: The second list.
        
        
        
            Returns:
        
                True if the lists are disjoint, False otherwise.
        
            """
        
            set1 = set(list1)
        
            set2 = set(list2)
        
            return len(set1.intersection(set2)) == 0

    def get_param_from_uri(self, uri: str, param: str) -> str:
        
            """Retrieves the value of a specified parameter from a URI string.
        
        
        
            Args:
        
                uri: The URI string.
        
                param: The parameter name.
        
        
        
            Returns:
        
                The parameter value as a string if it exists, or None if the parameter does not exist or is empty.
        
            """
        
            parsed_uri = urllib.parse.urlparse(uri)
        
            query_params = urllib.parse.parse_qs(parsed_uri.query)
        
            if param in query_params:
        
                return query_params[param][0]
        
            else:
        
                return None

    def split_with_escape(self, s: str, sep: str = ',', escape_char: str = '\\') -> List[str]:
        
            """Splits a string `s` using a separator `sep` and an escape character `escape_char`.
        
            The escape character allows the separator to be used within a substring.
        
            Args:
        
                s: The string to be split.
        
                sep: The separator character.
        
                escape_char: The escape character.
        
            """
        
            in_escape = False
        
            result = []
        
            substring = ''
        
            for c in s:
        
                if c == escape_char and not in_escape:
        
                    in_escape = True
        
                    continue
        
                elif c == sep and not in_escape:
        
                    result.append(substring)
        
                    substring = ''
        
                else:
        
                    substring += c
        
                in_escape = False
        
            if substring:
        
                result.append(substring)
        
            return result

    def pad_sequence(self, seq: List[Union[int, float]], seq_len: int, pad_token: Union[int, float] = 0) -> List[Union[int, float]]:
        
            """Pads a sequence to a specified length with a padding token.
        
        
        
            Args:
        
                seq: The sequence to pad.
        
                seq_len: The length to pad the sequence to.
        
                pad_token: The token to use for padding.
        
            """
        
            seq_len = max(seq_len, 0)  # Ensure the sequence length is non-negative
        
            seq = seq[:seq_len]  # Trim the sequence to the specified length
        
            return seq + [pad_token] * (seq_len - len(seq))  # Pad the sequence with the padding token

    def get_standard_deviation(self, array: List[int], mean: float = None) -> float:
        
            """Calculates the standard deviation of an array of integers.
        
        
        
            Args:
        
                array: The array of integers.
        
                mean: The mean of the array. If not provided, it is calculated.
        
        
        
            Returns:
        
                The standard deviation of the array.
        
        
        
            Raises:
        
                ValueError: If the array is empty.
        
            """
        
            if not array:
        
                raise ValueError("Cannot calculate the standard deviation of an empty array.")
        
            if mean is None:
        
                mean = sum(array) / len(array)
        
            std_dev = sqrt(sum((x - mean)**2 for x in array) / len(array))
        
            return std_dev

    def select_pairs(self, dictionary: Dict[str, int]) -> Dict[str, int]:
        
            """Selects the key-value pairs from a dictionary where the values are greater than or equal to 10.
        
        
        
            Args:
        
                dictionary: The input dictionary.
        
        
        
            Returns:
        
                A new dictionary containing only the selected key-value pairs.
        
            """
        
            result = {}
        
            for key, value in dictionary.items():
        
                if value >= 10:
        
                    result[key] = value
        
            return result

    def string_from_dict(self, dictionary: Dict[str, str]) -> str:
        
            """Constructs a string from a dictionary of string keys and values.
        
            Each key-value pair is represented as key=value, separated by commas and enclosed in curly braces.
        
            If a key has no corresponding value, it is represented as key=.
        
        
        
            Args:
        
                dictionary: A dictionary of string keys and values.
        
        
        
            Returns:
        
                A string representation of the dictionary in the desired format.
        
            """
        
            return "{" + ", ".join([f"'{k}'='{v}'" if v is not None else f"'{k}'=" for k, v in dictionary.items()]) + "}"

    def shift_elements(self, lst: List[int], n: int) -> List[int]:
        
            """Shifts the first n elements of a list to the end of the list.
        
        
        
            Args:
        
                lst: The input list.
        
                n: The number of elements to shift to the end of the list.
        
        
        
            Raises:
        
                ValueError: If n is larger than the length of the list.
        
            """
        
            if len(lst) < n:
        
                raise ValueError("n is larger than the length of the list")
        
        
        
            return lst[n:] + lst[:n]

    def unique_and_sorted(self, lst: List[int]) -> List[int]:
        
            """Creates a new list that contains all unique elements of the given list, sorted in ascending order.
        
        
        
            Args:
        
                lst: A list of integers.
        
        
        
            Returns:
        
                A new list that contains all unique elements of the given list, sorted in ascending order.
        
            """
        
            unique_lst = list(set(lst))
        
            unique_lst.sort()
        
            return unique_lst

    def exp_v2(self, x: Union[int, float], n: int) -> Union[int, float]:
        
            """Computes x^n in fewer than n multiplications using the square-and-multiply approach.
        
        
        
            Args:
        
                x: The base of the exponentiation.
        
                n: The exponent.
        
        
        
            Returns:
        
                The result of x^n.
        
            """
        
            if n <= 1:
        
                return x
        
            elif n % 2 == 0:
        
                return self.exp_v2(x, n // 2) * self.exp_v2(x, n // 2)
        
            else:
        
                return x * self.exp_v2(x, n - 1)

    def get_build_stage(self, build_number: Union[int, float]) -> str:
        
            """
        
            Returns the build stage corresponding to the given build number.
        
        
        
            Args:
        
                build_number: The build number.
        
            """
        
            if 0 <= build_number < 10:
        
                return "Alpha"
        
            elif 10 <= build_number < 50:
        
                return "Beta"
        
            elif 50 <= build_number < 100:
        
                return "Release Candidate"
        
            elif build_number == 100:
        
                return "Release"
        
            else:
        
                return "Unknown"

    def group_random_subsets(self, numbers: typing.List[int], k: int) -> typing.List[typing.List[int]]:
        
            """Groups a list of numbers into random k-sized subsets.
        
        
        
            Args:
        
                numbers: The list of numbers to group.
        
                k: The size of the subsets.
        
        
        
            Returns:
        
                A list of subsets.
        
            """
        
            random.shuffle(numbers)
        
            return [numbers[i:i+k] for i in range(0, len(numbers), k)]

    def get_branch_url(self, repo: str, branch: str) -> str:
        
            """Constructs a URL to a specific branch of a GitHub repo.
        
        
        
            Args:
        
                repo: The name of the GitHub repo.
        
                branch: The name of the branch.
        
        
        
            Returns:
        
                A URL string that follows the format `https://github.com/<repo>/tree/<branch>`.
        
            """
        
            return f"https://github.com/{repo}/tree/{branch}"

    def decode_string_or_bytes(self, input_value: Union[str, bytes], default_string: str = "") -> Union[str, None]:
        
            """Decodes a string or bytes object as a string if it's a bytes object.
        
            If it's already a string, it returns it without any modifications.
        
            Handles potential decoding errors by returning None or a default string.
        
        
        
            Args:
        
                input_value: The input value to be decoded.
        
                default_string: The default string to return in case of decoding errors.
        
            """
        
            if isinstance(input_value, str):
        
                return input_value
        
        
        
            try:
        
                decoded_string = input_value.decode("utf-8")
        
                return decoded_string
        
            except Exception:
        
                return default_string

    def average_point(self, points: List[Tuple[int, int]]) -> Tuple[int, int]:
        
            """Calculates the average point of a list of points.
        
        
        
            Args:
        
                points: A list of points represented as tuples in the form (x, y).
        
        
        
            Returns:
        
                The average point of the input points, rounded to the nearest integer.
        
            """
        
            return round(sum(x for x, y in points) / len(points)), round(sum(y for x, y in points) / len(points))

    def find_element(self, array: List[List[int]], element: int) -> Tuple[int, int]:
        
            """Finds the index of the first occurrence of a specific element in a 2D list.
        
        
        
            Args:
        
                array: The 2D list to search.
        
                element: The element to find.
        
        
        
            Returns:
        
                A tuple containing the indices of the row and column where the element is found.
        
                If the element is not found, returns `(-1, -1)`.
        
            """
        
            for i, row in enumerate(array):
        
                for j, col in enumerate(row):
        
                    if col == element:
        
                        return (i, j)
        
            return (-1, -1)

    def filter_list_without_loops(self, num_list: List[int]) -> List[int]:
        
            """Filters a list of integers to remove even numbers without using loops.
        
        
        
            Args:
        
                num_list: The list of integers to filter.
        
        
        
            Returns:
        
                The filtered list of integers.
        
            """
        
            return [num for num in num_list if num % 2 != 0]

    def max_change(self, numbers: List[int]) -> int:
        
            """Calculates the maximum change between any two integers in a list.
        
            Args:
        
                numbers: A list of integers.
        
            Returns:
        
                The maximum change between any two integers in the list.
        
            """
        
            if len(numbers) < 2:
        
                return 0
        
        
        
            numbers.sort()
        
            return numbers[-1] - numbers[0]

    def simulate_coin_toss(self, n: int) -> typing.List[int]:
        
            """Simulates `n` coin tosses and returns a list of 0s and 1s, where 0 represents tails and 1 represents heads.
        
        
        
            Args:
        
                n: The number of coin tosses to simulate.
        
        
        
            Returns:
        
                A list of 0s and 1s representing the results of the coin tosses.
        
            """
        
            return [random.randint(0, 1) for _ in range(n)]

    def find_first_substring(self, string: str, substring: str) -> int:
        
            """Finds the first occurrence of a substring within a string.
        
        
        
            Args:
        
                string: The string to search within.
        
                substring: The substring to search for.
        
        
        
            Returns:
        
                The index of the first occurrence of the substring, or -1 if the substring is not found.
        
            """
        
            if not string or not substring or len(substring) > len(string):
        
                return -1
        
        
        
            for i in range(len(string)):
        
                if string[i] == substring[0]:
        
                    for j in range(len(substring)):
        
                        if i + j >= len(string) or string[i + j] != substring[j]:
        
                            break
        
                    else:
        
                        return i
        
            return -1

    def select_first_and_last(self, rectangular_data: List[List[float]]) -> List[List[float]]:
        
            """Selects the first and last elements of each sub-list in a list of lists.
        
        
        
            Args:
        
                rectangular_data: A list of lists representing rectangular data.
        
        
        
            Returns:
        
                A list of lists containing just the first and last elements of each sub-list.
        
            """
        
            new_data = []
        
            for sublist in rectangular_data:
        
                first = sublist[0]
        
                last = sublist[-1]
        
                new_data.append([first, last])
        
            return new_data

    def sort_and_add(self, lst_of_lst: List[List[int]]) -> List[List[int]]:
        
            """Sorts the elements in each list within a list of lists and returns a new list.
        
        
        
            Args:
        
                lst_of_lst: A list of lists.
        
        
        
            Returns:
        
                A new list containing the sorted lists.
        
            """
        
            new_list = []
        
            for lst in lst_of_lst:
        
                sorted_lst = sorted(lst)
        
                if sorted_lst:  # Check if the sorted list is not empty
        
                    new_list.append(sorted_lst)
        
            return new_list

    def append_even(self, numbers: List[int]) -> List[int]:
        
            """Appends even numbers from a list to a new list.
        
        
        
            Args:
        
                numbers: A list of integers.
        
        
        
            Returns:
        
                A new list of even integers.
        
            """
        
            even_numbers = []
        
        
        
            for num in numbers:
        
                if num % 2 == 0:
        
                    even_numbers.append(num)
        
        
        
            return even_numbers

    def find_object_index(self, array: List[Any], object: Any) -> int:
        
            """Finds the index of an object in an array.
        
        
        
            Args:
        
                array: The array to search.
        
                object: The object to find.
        
        
        
            Returns:
        
                The index of the object in the array if found, otherwise `-1`.
        
            """
        
            for i, element in enumerate(array):
        
                if element == object:
        
                    return i
        
            return -1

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

    def get_first_key(self, data: Dict[str, Any]) -> str:
        
            """
        
            Returns the first key at the first level of a dictionary.
        
        
        
            Args:
        
                data: The dictionary to search for the first key.
        
        
        
            Returns:
        
                The first key at the first level of the dictionary as a string.
        
            """
        
            if not data:
        
                return None
        
        
        
            keys = list(data.keys())
        
            first_key = keys[0]
        
        
        
            if isinstance(data[first_key], dict):
        
                return self.get_first_key(data[first_key])
        
        
        
            return first_key

    def transform_attribute_name(self, attribute_name: str) -> str:
        
            """Transforms the input attribute name according to the mapping rules.
        
        
        
            Args:
        
                attribute_name: The input attribute name to be transformed.
        
        
        
            Returns:
        
                The transformed attribute name.
        
            """
        
            attribute_name = attribute_name.lower().strip()
        
            if "." in attribute_name:
        
                attribute_names = attribute_name.split(".")
        
            else:
        
                attribute_names = [attribute_name]
        
        
        
            for i, attribute_name in enumerate(attribute_names):
        
                attribute_name = attribute_name.replace(" ", "_")
        
                attribute_name = re.sub(r"\d+", lambda m: f"_{m.group(0)}", attribute_name)
        
                attribute_names[i] = attribute_name
        
        
        
            return "_".join(attribute_names)

    def html_entities(self, text: str) -> str:
        
            """
        
            Generates HTML entities from a given string by replacing special characters with their corresponding HTML entities.
        
            Args:
        
                text: The input string to be converted to HTML entities.
        
            """
        
            special_chars = {
        
                '&': '&amp;',
        
                '<': '&lt;',
        
                '>': '&gt;',
        
                '"': '&quot;'
        
            }
        
            regex = re.compile('|'.join(map(re.escape, special_chars)))
        
        
        
            def replace_special_chars(match):
        
                return special_chars[match.group()]
        
        
        
            return regex.sub(replace_special_chars, text)

    def get_initials(self, s: Union[str, None]) -> str:
        
            """Returns the initials of the words in the input string.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                The initials of the words in the input string.
        
            """
        
            if not isinstance(s, str) or not s.strip():
        
                return ""
        
        
        
            initials = []
        
            for word in s.split():
        
                initials.append(word[0])
        
        
        
            return "".join(initials)

    def sum_every_other(self, nums: List[int]) -> int:
        
            """Calculates the sum of every other element in a list of numbers.
        
        
        
            Args:
        
                nums: A list of numbers.
        
        
        
            Raises:
        
                IndexError: If the list has too few elements (< 2).
        
            """
        
            if len(nums) < 2:
        
                raise IndexError("Too few elements")
        
        
        
            total = 0
        
            for i in range(0, len(nums), 2):
        
                total += nums[i]
        
        
        
            return total

    def create_list_of_even_numbers(self, n: int) -> List[int]:
        
            """Creates a list of even numbers from 0 to n.
        
        
        
            Args:
        
                n: The upper limit of the range of even numbers.
        
        
        
            Raises:
        
                TypeError: If the input is not an integer.
        
                ValueError: If the input is a negative integer.
        
            """
        
            if not isinstance(n, int):
        
                raise TypeError('Input must be an integer.')
        
            if n < 0:
        
                raise ValueError('Input must be non-negative.')
        
        
        
            return [i for i in range(n + 1) if i % 2 == 0]

    def compute_square_roots(self, numbers: list[float]) -> list[float]:
        
            """Computes the square roots of all positive numbers in the input list.
        
        
        
            Args:
        
                numbers: A list of numbers.
        
        
        
            Returns:
        
                A list of square roots of positive numbers in the input list.
        
            """
        
            return [math.sqrt(x) for x in numbers if x > 0]

    def format_initializer_list(self, numbers: List[int]) -> str:
        
            """Formats a list of integers as a C++ initializer list.
        
        
        
            Args:
        
                numbers: A list of integers.
        
        
        
            Returns:
        
                A string representation of the formatted list.
        
            """
        
            formatted_list = "{" + ", ".join(map(str, numbers)) + "}"
        
            return formatted_list

    def coin_toss_experiment(self, n: int) -> typing.List[int]:
        
            """Simulates a coin toss experiment and returns a list of the number of heads obtained from each toss.
        
        
        
            Args:
        
                n: The number of times the coin is tossed.
        
        
        
            Returns:
        
                A list of the number of heads obtained from each toss.
        
            """
        
            tosses = [random.random() for _ in range(n)]
        
            heads_count = [0] * n
        
            for i, toss in enumerate(tosses):
        
                if toss < 0.5:
        
                    heads_count[i] += 1
        
            return heads_count

    def get_variable_type(self, value: Union[str, int, float, complex]) -> str:
        
            """Determines the variable type of the input value.
        
        
        
            Args:
        
                value: The input value to determine its type.
        
        
        
            Returns:
        
                The variable type as a string.
        
            """
        
            if type(value) is str:
        
                return "string"
        
            elif type(value) is int:
        
                return "int"
        
            elif type(value) is float:
        
                return "float"
        
            elif type(value) is complex:
        
                return "complex"
        
            else:
        
                return "other"

    def increment_list(self, numbers: List[int]) -> List[int]:
        
            """Increments each number in a list by one.
        
        
        
            Args:
        
                numbers: A list of numbers.
        
        
        
            Returns:
        
                A list with each number incremented by one.
        
            """
        
            return [x + 1 for x in numbers]

    def only_even(self, numbers: List[int]) -> List[int]:
        
            """Returns a new list with only even numbers from the input list.
        
        
        
            The function does not modify the original list in-place, and it maintains the order of the original list.
        
        
        
            Args:
        
                numbers: A list of numbers.
        
        
        
            Returns:
        
                A new list with only even numbers from the input list.
        
            """
        
            return [n for n in numbers if n % 2 == 0]

    def replace_separators(self, input_list: List[str]) -> List[str]:
        
            """Replaces `_` with `-` and vice versa in a list of strings.
        
        
        
            If a string is already separated by `_` or `-`, then the function removes the separators and returns the string as is.
        
        
        
            Args:
        
                input_list: A list of strings.
        
        
        
            Returns:
        
                A list of strings with `_` replaced with `-` and vice versa.
        
            """
        
            output_list = []
        
            for string in input_list:
        
                if "_" in string:
        
                    output_list.append(string.replace("_", "-"))
        
                elif "-" in string:
        
                    output_list.append(string.replace("-", "_"))
        
                else:
        
                    output_list.append(string)
        
            return output_list

    def find_first_index(self, strings: List[str], target: str) -> int:
        
            """Finds the first index at which a target string appears in a list of strings.
        
        
        
            Args:
        
                strings: A list of strings.
        
                target: The target string to find.
        
        
        
            Returns:
        
                The first index at which the target string appears in the list. If the target string is not found, returns `-1`.
        
            """
        
            for i, s in enumerate(strings):
        
                if s == target:
        
                    return i
        
            return -1

    def get_main_diagonal(self, matrix: List[List[float]]) -> List[float]:
        
            """Returns a new list of the elements on the main diagonal of a 2D list.
        
        
        
            The main diagonal of a matrix is the diagonal line of elements that connect from the top left to the bottom right of the matrix. In the provided 2D list, the diagonal elements are the elements in the i-th row and j-th column, where i = j.
        
        
        
            Args:
        
                matrix: A 2D list containing numbers.
        
        
        
            Returns:
        
                A new list containing the diagonal elements.
        
            """
        
            return [row[i] for i, row in enumerate(matrix)]

    def unary_operator(self, x: List[int]) -> List[int]:
        
            """Applies a unary operator to each element of the input list and returns the resulting list.
        
        
        
            The unary operator is defined as:
        
            $$
        
            f(\mathbf{x}) = 2\mathbf{x} + 1
        
            $$
        
        
        
            Args:
        
                x: The input list of integers.
        
        
        
            Returns:
        
                The resulting list of integers.
        
            """
        
            result = []
        
            for element in x:
        
                result.append(2 * element + 1)
        
            return result

    def rotate_cells_clockwise(self, matrix: List[List[int]]) -> List[List[int]]:
        
            """Rotates the given matrix clockwise by 90 degrees.
        
        
        
            The matrix is represented as a 2D array of integers. The function returns a new matrix rotated by 90 degrees clockwise.
        
        
        
            Args:
        
                matrix: The input matrix represented as a 2D array of integers.
        
        
        
            Returns:
        
                A new matrix rotated by 90 degrees clockwise.
        
            """
        
            n = len(matrix)
        
            rotated_matrix = [[0] * n for _ in range(n)]
        
            for i in range(n):
        
                for j in range(n):
        
                    rotated_matrix[j][i] = matrix[i][j]
        
            for i in range(n):
        
                rotated_matrix[i] = rotated_matrix[i][::-1]
        
            return rotated_matrix

    def replace_hyphens(self, string: str) -> str:
        
            """Replaces all hyphens with underscores in a given string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                A new string with all hyphens replaced with underscores.
        
            """
        
            return re.sub(r'-', '_', string)

    def find_search_term(self, content: str, term: str) -> Optional[str]:
        
            """Searches for a search term in a longer string and returns the first occurrence.
        
            If there is no match, returns an empty string.
        
            Args:
        
                content: The longer string to search in.
        
                term: The search term to find.
        
            """
        
            index = content.find(term)
        
            if index == -1:
        
                return ""
        
            return content[index:]

    def get_param_value(self, param_name: str, default_value: Optional[str] = None, boolean_flag: bool = False) -> Optional[str]:
        
            """
        
            Retrieves the value of a command-line parameter.
        
            If the `boolean_flag` is set to `True`, it returns the `default_value` if it is not `None`.
        
            Args:
        
                param_name: The name of the command-line parameter.
        
                default_value: The default value for the parameter. If `None`, no default value is available.
        
                boolean_flag: A boolean flag that, when set to `True`, will return the `default_value` if it is not `None`.
        
            """
        
            if boolean_flag and default_value is not None:
        
                return default_value

    def format_diff_minutes(self, diff_minutes: Union[int, float]) -> str:
        
            """Formats a number of minutes as a string with a 1-unit suffix.
        
        
        
            Args:
        
                diff_minutes: A positive integer or float representing the number of minutes.
        
        
        
            Returns:
        
                A string representing the formatted time difference.
        
            """
        
            if diff_minutes == 1:
        
                return f"{diff_minutes} minute ago"
        
            elif diff_minutes == 2:
        
                return f"{diff_minutes} minutes ago"
        
            else:
        
                return f"{diff_minutes} minutes ago"

    def find_nth_fibonacci_memoized(self, n: int) -> int:
        
            """Returns the nth Fibonacci number using memoization.
        
        
        
            Args:
        
                n: The position of the Fibonacci number to find.
        
        
        
            Returns:
        
                The nth Fibonacci number.
        
            """
            fib_cache: Dict[int, int] = {0: 0, 1: 1, 2: 1}
        
            if n < 0:
        
                n = len(fib_cache) + n
        
        
        
            if n in fib_cache:
        
                return fib_cache[n]
        
        
        
            if n not in fib_cache:
        
                fib_cache[n] = self.find_nth_fibonacci_memoized(n-1) + self.find_nth_fibonacci_memoized(n-2)
        
        
        
            return fib_cache[n]

    def convert_int_to_string_with_base(self, num: int, base: Union[str, int]) -> str:
        
            """Converts an integer into a string with a given base.
        
            Args:
        
                num: The integer to be converted.
        
                base: The base to convert the integer to.
        
            """
        
            return f"{num:b}" if base == "binary" else f"{num:o}" if base == "octal" else f"{num:d}" if base == "decimal" else f"{num:x}"

    def trim_trailing_dot(self, string: str) -> Optional[str]:
        
            """Trims the trailing period (dot) character from a given string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The input string without the trailing period (dot) character, or the original string if it does not end with a period.
        
            """
        
            if string.endswith('.'):
        
                return string[:-1]
        
            return string

    def find_start_end_indices(self, input_str: str, sub_str: str) -> Tuple[int, int]:
        
            """
        
            Finds the start and end indices of the first occurrence of a sub-string in an input string.
        
        
        
            Args:
        
                input_str: The input string to search in.
        
                sub_str: The sub-string to search for.
        
        
        
            Returns:
        
                A tuple containing the start and end indices of the first occurrence of the sub-string in the input string.
        
                If the sub-string is not found, returns (-1, -1).
        
            """
        
            start_index = input_str.find(sub_str)
        
            if start_index == -1:
        
                return (-1, -1)
        
            end_index = start_index + len(sub_str) - 1
        
            return (start_index, end_index)

    def move_negatives(self, lst: List[int]) -> List[int]:
        
            """Moves all negative numbers to the back of the list.
        
        
        
            Args:
        
                lst: A list of integers.
        
        
        
            Returns:
        
                A new list with all negative numbers at the back.
        
            """
        
            new_lst = lst[:]  # Making a shallow copy of the input list
        
            for i, num in enumerate(lst):
        
                if num < 0:
        
                    new_lst.remove(num)
        
                    new_lst.append(num)
        
            return new_lst

    def shift_list(self, lst: List[int], n: int) -> List[int]:
        
            """Shifts the elements of a list by `n` indexes.
        
            Args:
        
                lst: The input list of numbers.
        
                n: The number of indexes to shift the elements.
        
            """
        
            return lst[n:] + lst[:n]

    def sum_of_positive(self, numbers: List[Union[int, float]]) -> Union[int, float, None]:
        
            """Calculates the sum of all positive numbers in a list.
        
            Args:
        
                numbers: A list of numbers.
        
            Returns:
        
                The sum of all positive numbers in the list, or None if the list is empty.
        
            """
        
            if not isinstance(numbers, list):
        
                return None
        
            total = 0
        
            for num in numbers:
        
                if num > 0:
        
                    total += num
        
            return total if numbers else None

    def pythagorean_triples(self, n: int) -> List[Tuple[int, int, int]]:
        
            """Generates a list of Pythagorean triples (a, b, c) such that a^2 + b^2 = c^2 and a + b + c <= n.
        
        
        
            Args:
        
                n: The maximum sum of the entries in the triples.
        
        
        
            Returns:
        
                A list of Pythagorean triples.
        
            """
        
            triples = []
        
            for a in range(1, n + 1):
        
                for b in range(1, n + 1):
        
                    c = (a ** 2 + b ** 2) ** 0.5
        
                    if c.is_integer() and a + b + c <= n:
        
                        triples.append((a, b, int(c)))
        
        
        
            return triples

    def find_first_geq(self, nums: List[int]) -> int:
        
            """Finds the index of the first element that is greater or equal to the maximum value in a list of integers.
        
        
        
            Args:
        
                nums: A list of integers.
        
        
        
            Returns:
        
                The index of the first element that is greater or equal to the maximum value in the list. If there is no such element, returns -1.
        
            """
        
            max_val = max(nums)
        
            for i, num in enumerate(nums):
        
                if num >= max_val:
        
                    return i
        
            return -1

    def find_negative(self, x: List[int]) -> int:
        
            """Finds the index of the first negative value in a list of integers `x`.
        
        
        
            Args:
        
                x: A list of integers.
        
        
        
            Returns:
        
                The index of the first negative value in `x` if it exists, otherwise -1.
        
            """
        
            for i, val in enumerate(x):
        
                if val < 0:
        
                    return i
        
            return -1

    def format_number(self, number: int) -> str:
        
            """Formats a number with a prefix "num" and a suffix 0.
        
        
        
            Args:
        
                number: The number to format.
        
        
        
            Returns:
        
                The formatted string.
        
            """
        
            return f"num{number}0"

    def first_k(self, L: List[int], k: int) -> List[int]:
        
            """Returns the first k elements of a list L if k is less than or equal to the length of L. Otherwise, returns L.
        
            Args:
        
                L: A list of integers.
        
                k: The number of elements to return.
        
            """
        
            if k <= len(L):
        
                return L[:k]
        
            else:
        
                return L

    def sum_of_elements(self, lst: List[int]) -> int:
        
            """Computes the sum of all elements in a list using recursion.
        
        
        
            Args:
        
                lst: The input list of integers.
        
        
        
            Returns:
        
                The sum of all elements in the list.
        
            """
        
            def helper(lst: List[int], idx: int) -> int:
        
                """Recursive helper function to traverse the list and compute the sum.
        
        
        
                Args:
        
                    lst: The input list of integers.
        
                    idx: The current index in the list.
        
        
        
                Returns:
        
                    The sum of elements from the current index to the end of the list.
        
                """
        
                if idx == len(lst):
        
                    return 0
        
                else:
        
                    return lst[idx] + helper(lst, idx + 1)
        
        
        
            return helper(lst, 0)

    def select_first_element_of_each_list(self, lst: List[List[int]]) -> List[int]:
        
            """Selects the first element of each list in a list of lists.
        
        
        
            Args:
        
                lst: A list of lists.
        
        
        
            Raises:
        
                TypeError: If the input is not a list.
        
                ValueError: If the input is not a list of lists.
        
            """
        
            if not isinstance(lst, list):
        
                raise TypeError('Input must be a list')
        
            if not all(isinstance(l, list) for l in lst):
        
                raise ValueError('Input must be a list of lists')
        
            return [l[0] for l in lst if l]

    def create_bulleted_list(self, items: List[str], bold: bool = False) -> str:
        
            """Creates a bulleted list from a list of strings.
        
            Args:
        
                items: A list of strings to be formatted as a bulleted list.
        
                bold: A boolean indicating whether the items should be bolded.
        
            """
        
            bullet_items = []
        
            for item in items:
        
                bullet_item = f"<li>{item}</li>"
        
                if bold:
        
                    bullet_item = f"<li><b>{item}</b></li>"
        
                bullet_items.append(bullet_item)
        
            return f"<ul>{''.join(bullet_items)}</ul>"

    def find_minimum_distance(self, points: list[tuple[float, float]]) -> float:
        
            """Calculates the minimum distance between any two points in a list of 2D coordinates.
        
            Args:
        
                points: A list of 2D coordinates (x, y).
        
            Returns:
        
                The minimum distance between any two points.
        
            """
        
            if len(points) < 2:
        
                return 0
        
            min_dist = math.inf
        
            for i in range(len(points) - 1):
        
                for j in range(i + 1, len(points)):
        
                    x1, y1 = points[i]
        
                    x2, y2 = points[j]
        
                    dist = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
        
                    if dist < min_dist:
        
                        min_dist = dist
        
        
        
            return min_dist

    def sqrt_rounded_up(self, x: Union[int, float]) -> int:
        
            """Calculates the square root of a number rounded up to the nearest integer.
        
        
        
            Args:
        
                x: The input number.
        
        
        
            Returns:
        
                The square root of the input number rounded up to the nearest integer.
        
            """
        
            i = 1
        
            curr_sq = 1
        
            while curr_sq < x:
        
                i += 1
        
                curr_sq = i * i
        
            return i

    def remove_consecutive_spaces(self, s: str) -> str:
        
            """Removes all consecutive spaces in a string using regular expressions.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                The cleaned string with all consecutive spaces replaced by a single space.
        
            """
        
            return re.sub(r'\s+', ' ', s)

    def get_meaningful_chars(self, string: AnyStr) -> AnyStr:
        
            """
        
            Returns a new string that contains all the meaningful (alphanumeric and whitespace) characters from the original string.
        
        
        
            Args:
        
                string: The input string.
        
            """
        
            new_string = ''
        
            for char in string:
        
                if char.isalnum() or char.isspace():
        
                    new_string += char
        
            return new_string

    def reverse_string_list(self, string_list: List[str]) -> List[str]:
        
            """Reverses the order of a list of strings.
        
        
        
            Args:
        
                string_list: A list of strings.
        
        
        
            Returns:
        
                A reversed copy of the input list. If the input list is empty, returns an empty list.
        
                If the input list contains only the string "N/A", returns a list with only the string "N/A".
        
            """
        
            if not string_list:
        
                return []
        
            elif len(string_list) == 1 and string_list[0] == "N/A":
        
                return ["N/A"]
        
            else:
        
                return string_list[::-1]

    def get_first_and_last_items(self, input_list: List[int]) -> List[int]:
        
            """Returns a sublist containing only the first and last two elements of the input list.
        
        
        
            Args:
        
                input_list: The input list or array.
        
        
        
            Returns:
        
                A sublist containing the first and last two elements of the input list.
        
                If the input list has fewer than four elements, returns an empty list.
        
            """
        
            if len(input_list) >= 4:
        
                return input_list[:2] + input_list[-2:]
        
            else:
        
                return []

    def multiply_and_add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        
            """Computes the result of (a * b) + (a + b).
        
        
        
            Args:
        
                a: The first number.
        
                b: The second number.
        
            """
        
            return (a * b) + (a + b)

    def encode_time(self, timestamp: Union[int, float]) -> str:
        
            """Converts a timestamp in seconds to a string in the format of 'hh:mm:ss'.
        
        
        
            Args:
        
                timestamp: The timestamp in seconds.
        
            """
        
            hours = timestamp // 3600
        
            minutes = (timestamp % 3600) // 60
        
            seconds = timestamp % 60
        
            return f'{hours:02d}:{minutes:02d}:{seconds:02d}'

    def create_list(self, n: int) -> List[int]:
        
            """Creates a list of integers of length `n` that starts with `1` and increments by `1` each time until it reaches `n`.
        
            The function ensures that `n` is a positive integer.
        
            If `n` is a negative integer, the function returns an empty list.
        
            If `n` is `0`, the function returns a list with a single element of `1`.
        
        
        
            Args:
        
                n: The length of the list.
        
        
        
            Returns:
        
                A list of integers.
        
            """
        
            if n < 0:
        
                return []
        
            elif n == 0:
        
                return [1]
        
        
        
            result = []
        
            for i in range(1, n + 1):
        
                result.append(i)
        
            return result

    def find_integers(self, list1: List[int], list2: List[int]) -> List[int]:
        
            """Finds integers that are in the first list but not in the second list.
        
            Args:
        
                list1: The first list of integers.
        
                list2: The second list of integers.
        
            """
        
            set1 = set(list1)
        
            set2 = set(list2)
        
            return list(set1 - set2)

    def flatten_list_dynamic(self, input_list: List[List[Any]]) -> List[Any]:
        
            """Flattens a list of lists using dynamic programming.
        
        
        
            Args:
        
                input_list: The list of lists to be flattened.
        
        
        
            Returns:
        
                A flattened list.
        
            """
        
            output_list = []
        
            for sublist in input_list:
        
                for element in sublist:
        
                    output_list.append(element)
        
            return output_list

    def find_sum_of_all_combinations(self, array1: List[int], array2: List[int]) -> List[int]:
        
            """Finds the sum of all possible combinations of two given integer arrays.
        
        
        
            Args:
        
                array1: A list of integers.
        
                array2: A list of integers.
        
        
        
            Returns:
        
                A list of integers representing the sum of each combination.
        
            """
        
            sums = []
        
            for i in array1:
        
                for j in array2:
        
                    sums.append(i + j)
        
            return sums

    def int_list_to_hex(self, int_list: List[int]) -> str:
        
            """Converts a list of integers into a hex string representation.
        
            Each integer is an ASCII character code, and the function returns a string that represents the ASCII values as a hexadecimal.
        
            Args:
        
                int_list: A list of integers.
        
            """
        
            hex_str = ""
        
            for i in int_list:
        
                hex_str += hex(i)
        
            return hex_str

    def generate_char(self, ) -> str:
        
            """Generates a random character from a list of lowercase letters and numbers.
        
        
        
            Args:
        
                None
        
        
        
            Returns:
        
                A random character from the list of lowercase letters and numbers.
        
            """
            self.all_characters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
            return random.choice(self.all_characters)

    def remove_nonalnum(self, s: AnyStr) -> AnyStr:
        
            """Removes any non-alphanumeric characters from the input string and removes leading and trailing whitespace.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                The filtered string with only alphanumeric characters and no leading or trailing whitespace.
        
            """
        
            filtered = ''.join(c for c in s if c.isalnum())
        
            return filtered.strip()

    def get_unicode_character_info(self, char: str) -> str:
        
            """
        
            Returns a string containing the name of the character, along with its encoding in UTF-8.
        
        
        
            Args:
        
                char: The Unicode character.
        
            """
        
            code_point = ord(char)
        
            name = unicodedata.name(char)
        
            normalized_char = unicodedata.normalize('NFC', char)
        
            utf8_encoding = normalized_char.encode('utf-8')
        
            return f'{name} (U+{code_point:04X}, UTF-8: {" ".join(["%02X" % b for b in utf8_encoding])})'

    def find_intervals(self, numbers: List[int]) -> List[List[int]]:
        
            """Finds non-overlapping intervals that cover all the given integers.
        
        
        
            Args:
        
                numbers: A non-empty list of integers.
        
        
        
            Returns:
        
                A list of non-overlapping intervals that cover all the given integers.
        
            """
        
            numbers.sort()
        
            intervals = []
        
            current_interval = None
        
            for num in numbers:
        
                if current_interval is None or num == current_interval[1] + 1:
        
                    if current_interval is None:
        
                        current_interval = [num, num]
        
                    else:
        
                        current_interval[1] = num
        
                else:
        
                    intervals.append(current_interval)
        
                    current_interval = [num, num]
        
            if current_interval is not None:
        
                intervals.append(current_interval)
        
        
        
            return intervals

    def strip_timezone_info(self, date_str: str) -> str:
        
            """Removes the timezone information in the given date string.
        
            Args:
        
                date_str: The date string to remove the timezone information from.
        
            Returns:
        
                The string without the timezone information.
        
            Raises:
        
                ValueError: If the timezone information is missing.
        
            """
        
            try:
        
                parsed_date = parser.parse(date_str)
        
            except ValueError as e:
        
                raise ValueError(f"Invalid date format: {date_str}")
        
        
        
            stripped_date = parsed_date.replace(tzinfo=None)
        
            return stripped_date.strftime("%Y-%m-%dT%H:%M:%S")

    def skip_first(self, string: Union[str, bytes]) -> Union[str, bytes]:
        
            """Returns a new string with all the same characters except the first one.
        
        
        
            Args:
        
                string: The input string.
        
            """
        
            return string[1:]

    def flatten_list_with_type_validation(self, x: List[List]) -> List:
        
            """Flattens a list of lists, but only if all the elements in the top-level list are lists.
        
            If there is an element that is not a list, the function raises a TypeError exception.
        
        
        
            Args:
        
                x: A list of lists.
        
        
        
            Raises:
        
                TypeError: If any element in the top-level list is not a list.
        
            """
        
            flattened = []
        
        
        
            for element in x:
        
                if not isinstance(element, list):
        
                    raise TypeError('Only lists can be flattened')
        
                flattened.extend(element)
        
        
        
            return flattened

    def find_k_max(self, nums: List[int], k: int) -> List[int]:
        
            """Finds the k largest elements from the list in descending order.
        
        
        
            Args:
        
                nums: A list of numbers.
        
                k: The number of largest elements to return.
        
        
        
            Returns:
        
                A list of the k largest elements from the input list in descending order.
        
            """
        
            return sorted(nums, reverse=True)[:k]

    def find_index_and_value(self, lst: List[int], value: int) -> Union[Tuple[int, int], None]:
        
            """Finds the first occurrence of a target value in a list of integers and returns a tuple containing both the index and the value.
        
        
        
            Args:
        
                lst: A list of integers.
        
                value: The target value to find in the list.
        
        
        
            Returns:
        
                A tuple containing the index and value of the first occurrence of the target value in the list, or `None` if the value is not found.
        
            """
        
            for i, item in enumerate(lst):
        
                if item == value:
        
                    return i, item
        
            return None

    def json_encode(self, string: str) -> str:
        
            """Encodes a JSON string.
        
        
        
            Args:
        
                string: The string to encode.
        
        
        
            Returns:
        
                A JSON-encoded representation of the string.
        
            """
        
            return json.dumps(string)

    def add_list_elements(self, nums: List[int]) -> int:
        
            """Calculates the sum of the elements in a list of numbers.
        
            Args:
        
                nums: A list of numbers.
        
            """
        
            if len(nums) == 0:
        
                return 0
        
            return sum(nums)

    def int_to_hex_string(self, num: Union[int, float]) -> str:
        
            """Converts an integer or float to its hexadecimal representation as a string.
        
            The string is zero-padded on the left to have a length of at least 8 digits.
        
            Args:
        
                num: The integer or float to be converted.
        
            """
        
            hex_str = hex(int(num))[2:].upper()  # Remove the leading '0x'
        
            return f'{hex_str:0>8}'  # Format the string with zero-padding

    def remove_all_duplicates(self, lst: List[int]) -> List[int]:
        
            """Removes all duplicates from a list and keeps the last occurrence of each element.
        
            Args:
        
                lst: The input list.
        
            """
        
            indices = {}
        
            new_lst = []
        
            for i, elem in enumerate(lst):
        
                if elem not in indices:
        
                    indices[elem] = i
        
                    new_lst.append(elem)
        
            return new_lst

    def sum_unique_values(self, lst: List[int]) -> int:
        
            """Calculates the sum of all unique values in a list of integers.
        
            Args:
        
                lst: A list of integers.
        
            Returns:
        
                The sum of all unique values in the list.
        
            """
        
            counts: Dict[int, int] = {}  # Dictionary to keep track of counts
        
            for num in lst:
        
                counts[num] = counts.get(num, 0) + 1  # Increment count for each value
        
            return sum(num for num in counts if counts[num] == 1)  # Sum only the unique values

    def nusselt_criterion(self, flow_type: str, reynolds_number: float) -> float:
        
            """Calculates the Nusselt criterion for the given flow type and Reynolds number.
        
        
        
            Args:
        
                flow_type: Either "laminar" or "turbulent".
        
                reynolds_number: The Reynolds number.
        
        
        
            Raises:
        
                Exception: If the flow type is not valid.
        
            """
        
            if flow_type == "laminar":
        
                return 0.023 * (reynolds_number ** 0.8)
        
            elif flow_type == "turbulent":
        
                return 0.037 * (reynolds_number ** 0.8)
        
            else:
        
                raise Exception("Invalid flow type")

    def format_number_with_precision(self, x: float, p: int) -> str:
        
            """Formats a floating-point number `x` with a given precision `p`.
        
            If `x` is less than 0.001, it formats it using scientific notation.
        
            Args:
        
                x: The floating-point number to format.
        
                p: The precision to use for formatting.
        
            """
        
            if x < 0.001:
        
                return format(x, f'.{p}e')
        
            else:
        
                return format(x, f'.{p}f')

    def unique_sorted_intersection_list(self, list1: List[int], list2: List[int]) -> List[int]:
        
            """
        
            Find the unique elements in the intersection of two lists.
        
        
        
            Args:
        
                list1: The first list.
        
                list2: The second list.
        
        
        
            Returns:
        
                A sorted list containing only the unique elements that are present in both lists.
        
            """
        
            return sorted({x for x in set(list1) & set(list2)})

    def calculate_x(self, m: float, c: float) -> float:
        
            """Calculates the value of x for a linear equation given the slope and intercept.
        
            The line equation is represented by `y = mx + c`, where m is the slope and c is the intercept.
        
            The function takes two arguments: `m` for the slope and `c` for the intercept.
        
            Args:
        
                m: The slope of the line.
        
                c: The intercept of the line.
        
            Returns:
        
                The value of x.
        
            """
        
            return (0 - c) / m

    def multiply_list(self, input_list: List[float], constant: float) -> List[float]:
        
            """Multiplies every element in a list by a constant value.
        
        
        
            Args:
        
                input_list: The list of numbers to be multiplied.
        
                constant: The constant value to multiply each element by.
        
            """
        
            for i in range(len(input_list)):
        
                input_list[i] = input_list[i] * constant
        
            return input_list

    def convert_string_to_array(self, string: str) -> List[int]:
        
            """Converts a string of digits, separated by commas and/or spaces, into an array of integers.
        
            Args:
        
                string: The input string.
        
            """
        
            string = "".join(string.split(","))
        
            string = "".join(string.split(" "))
        
            return [int(s) for s in string]

    def find_common_elements(self, list1: List[int], list2: List[int]) -> List[int]:
        
            """Finds the common elements between two lists, removes duplicates, and sorts the resulting list in ascending order.
        
        
        
            Args:
        
                list1: The first list.
        
                list2: The second list.
        
        
        
            Returns:
        
                A sorted list of unique common elements.
        
            """
        
            common_elements = list(set(list1).intersection(list2))
        
            unique_elements = list(set(common_elements))
        
            sorted_elements = sorted(unique_elements)
        
            return sorted_elements

    def get_fully_qualified_function_name(self, package_name: Union[str, None], function_name: str) -> str:
        
            """Creates a fully qualified function name from a package name and a function name.
        
        
        
            Args:
        
                package_name: The name of the package.
        
                function_name: The name of the function.
        
        
        
            Returns:
        
                A string that represents the fully qualified function name.
        
            """
        
            return f'{package_name}.{function_name}'

    def remove_spaces(self, string: str) -> str:
        
            """Removes all spaces from a given string and returns the resulting string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The input string with all spaces removed.
        
            """
        
            result: List[str] = []
        
            for char in string:
        
                if char != ' ':
        
                    result.append(char)
        
            return ''.join(result)

