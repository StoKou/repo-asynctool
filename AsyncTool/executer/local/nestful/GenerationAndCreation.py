from collections import Counter
from typing import List, Dict, Tuple, Union, Tuple, Any, Optional
import hashlib
import pickle
import random
import re
import statistics
import string
import time
import typing
import urllib.parse

random.seed(42)

class GenerationAndCreation:
    def __init__(self):
        """初始化数据结构和集合管理类"""
        self.config = {}  # 初始化为空json

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, GenerationAndCreation):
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

    def generate_subsets(self, nums: List[int]) -> List[List[int]]:
        
            """
        
            Generates all possible combinations of the given `nums` as a list of lists.
        
            The returned subsets are sorted by the sum of the numbers in the subset
        
            and do not contain duplicate numbers.
        
            Args:
        
                nums: A list of integers.
        
            """
        
            nums = sorted(set(nums))
        
        
        
            def generate(index: int, subset: List[int]):
        
                if index == len(nums):
        
                    result.append(subset)
        
                    return
        
                generate(index + 1, subset + [nums[index]])
        
                generate(index + 1, subset)
        
        
        
            result = []
        
            generate(0, [])
        
            return sorted(result, key=sum)

    def sanitize(self, string: str) -> Optional[str]:
        
            """Sanitizes a string by replacing non-alphanumeric characters with a space,
        
            removing duplicate spaces, and checking if the string is empty after sanitization.
        
            Args:
        
                string: The input string to be sanitized.
        
            Returns:
        
                The sanitized string if it is not empty, otherwise an empty string.
        
            """
        
            sanitized = re.sub(r"[^0-9a-zA-Z]", " ", string)
        
            sanitized = " ".join(sanitized.split())
        
            return sanitized if len(sanitized) > 0 else ""

    def add_1(self, numbers: List[int]) -> List[int]:
        
            """Adds 1 to each number in the list.
        
        
        
            Args:
        
                numbers: A list of numbers.
        
        
        
            Returns:
        
                A list of numbers with 1 added to each number.
        
            """
        
            new_numbers = []
        
            for number in numbers:
        
                try:
        
                    new_number = number + 1
        
                    new_numbers.append(new_number)
        
                except TypeError:
        
                    new_numbers.append(number)
        
            return new_numbers

    def generate_method_name(self, params: List[str]) -> str:
        
            """Generates a method name from a set of input parameters.
        
            The method name is a concatenation of the input parameter names, separated by underscores.
        
            Args:
        
                params: A list of input parameter names.
        
            """
        
            return '_'.join(params)

    def escape_reserved_keywords(self, string: str) -> str:
        
            """Escapes any reserved Python keywords in a string so that they can be used as variable names.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The input string with any reserved keywords escaped.
        
            """
        
            reserved_keywords: List[str] = ['False', 'class', 'finally', 'is', 'return', 'None', 'continue', 'for', 'lambda', 'try', 'True', 'def', 'from', 'nonlocal', 'while', 'and', 'del', 'global', 'not', 'with', 'as', 'elif', 'if', 'or', 'yield', 'assert', 'else', 'import', 'pass', 'break', 'except', 'in', 'raise']
        
        
        
            if string in reserved_keywords:
        
                return string + '_'
        
            else:
        
                return string

    def generate_random_index(self, input_list: List[int]) -> int:
        
            """Generates a random index based on the probability distribution of each element's occurrence in the input list.
        
        
        
            Args:
        
                input_list: A list of integers.
        
        
        
            Returns:
        
                The random index.
        
            """
        
            total_sum = sum(input_list)
        
            random_num = random.randint(0, total_sum)
        
            cumulative_sum = 0
        
            random_index = -1
        
        
        
            for index, elem in enumerate(input_list):
        
                cumulative_sum += elem
        
                if cumulative_sum >= random_num:
        
                    random_index = index
        
                    break
        
        
        
            return random_index

    def sum_of_arithmetic_series(self, first_term: Union[int, float], common_difference: Union[int, float], num_terms: int) -> Union[int, float]:
        
            """Calculates the sum of an arithmetic series with a given first term, common difference, and number of terms.
        
        
        
            Args:
        
                first_term: The first term of the series.
        
                common_difference: The common difference between consecutive terms.
        
                num_terms: The number of terms in the series.
        
        
        
            Returns:
        
                The sum of the arithmetic series.
        
            """
        
            if num_terms <= 0:
        
                return 0
        
            if common_difference == 0:
        
                return first_term * num_terms
        
            return (num_terms * (2 * first_term + (num_terms - 1) * common_difference)) // 2

    def generate_doc_id(self, user_id: Union[str, int], file_name: str) -> str:
        
            """Generates a document ID based on a given user ID and file name.
        
            The ID is a combination of the user ID and the file name, with a dash (-) character as the separator.
        
            Args:
        
                user_id: The user ID.
        
                file_name: The file name.
        
            """
        
            return f'{user_id}-{file_name}'

    def concatenate_with_space(self, x: str, y: str) -> Union[str, None]:
        
            """Concatenates two strings `x` and `y` with a space in between.
        
            If one of the strings is empty, returns the other string instead.
        
            Uses string interpolation to format the return value.
        
        
        
            Args:
        
                x: The first string.
        
                y: The second string.
        
            """
        
            if len(x) == 0:
        
                return y
        
            if len(y) == 0:
        
                return x
        
            return f"{x} {y}"

    def complement_dna_sequence(self, dna_sequence: str) -> str:
        
            """Complements a DNA sequence by mapping nucleotides according to the given rules.
        
        
        
            Args:
        
                dna_sequence: The DNA sequence to be complemented.
        
        
        
            Returns:
        
                The complemented DNA sequence.
        
            """
        
            complement_map: Dict[str, str] = {
        
                'A': 'T',
        
                'C': 'G',
        
                'G': 'C',
        
                'T': 'A'
        
            }
        
        
        
            complemented_sequence: str = ''
        
        
        
            for nucleotide in dna_sequence:
        
                complemented_sequence += complement_map.get(nucleotide, nucleotide)
        
        
        
            return complemented_sequence

    def generate_pair_of_numbers(self, random_seed: int = None) -> tuple:
        
            """
        
            Function to generate a pair of numbers x and y that are uniformly random and are in the range of [0, 1000000000].
        
            Args:
        
                random_seed: (optional) a seed for the random number generator. If not provided, a random seed will be generated.
        
            """
        
            if random_seed is None:
        
                random_seed = random.randint(0, 1000000000)
        
            random.seed(random_seed)
        
            x = random.randrange(0, 1000000000)
        
            y = random.randrange(0, 1000000000)
        
            return x, y

    def generate_random_phrase(self, ) -> str:
        
            """Generates a random verbal phrase based on the template: "She (verb) (adverb) the (adjective) (noun)."
        
        
        
            Args:
        
                None
        
        
        
            Returns:
        
                A string containing the generated phrase.
        
            """
            VERBS: List[str] = ["walked", "ran", "jumped"]

            ADVERBS: List[str] = ["quickly", "slowly", "noisily"]

            ADJECTIVES: List[str] = ["big", "small", "tall"]

            NOUNS: List[str] = ["dog", "cat", "bird"]
        
            verb = random.choice(VERBS)
        
            adverb = random.choice(ADVERBS)
        
            adjective = random.choice(ADJECTIVES)
        
            noun = random.choice(NOUNS)
        
            return f"She {verb} {adverb} the {adjective} {noun}."

    def replace_is_with_isnt(self, string: str) -> str:
        
            """Replaces all occurrences of the word "is" with "isn't" in the input string.
        
        
        
            Args:
        
                string: The input string to be processed.
        
        
        
            Returns:
        
                The modified string with all occurrences of the word "is" replaced with "isn't".
        
            """
        
            return re.sub(r'\bis\b', "isn't", string)

    def generate_css_color(self, hex_color: str) -> str:
        
            """Generates a CSS color string from a hex color string.
        
        
        
            Args:
        
                hex_color: A hex color string without the leading hash.
        
        
        
            Returns:
        
                A CSS color string in the format 'rgb(r,g,b)'.
        
            """
        
            r = int(hex_color[:2], base=16)
        
            g = int(hex_color[2:4], base=16)
        
            b = int(hex_color[4:6], base=16)
        
        
        
            return f'rgb({r},{g},{b})'

    def create_list_of_duplicates(self, item: Any, n: int) -> list:
        
            """Creates a list of duplicates of an object n times using list comprehension.
        
            Args:
        
                item: The object to be duplicated.
        
                n: The number of times to duplicate the object.
        
            """
        
            return [item] * n

    def count_empty_strings(self, strings: List[Union[str, None]]) -> int:
        
            """Counts the number of empty strings in a collection of strings.
        
        
        
            Args:
        
                strings: A collection of strings.
        
        
        
            Returns:
        
                The number of empty strings in the collection.
        
            """
        
            count = 0
        
            for string in strings:
        
                if string is None:
        
                    continue
        
                if string == '':
        
                    count += 1
        
            return count

    def generate_random_integer(self, upper_bound: float) -> int:
        
            """Generates a random integer value between 0 and a specified upper bound.
        
            The function ensures that the generated value is not a multiple of 3 or 5.
        
            Args:
        
                upper_bound: The upper bound for the random value.
        
            """
        

        
            random_value = random.randrange(int(upper_bound))
    
            if random_value % 3 != 0 and random_value % 5 != 0:
    
                return random_value

    def sum_less_than_n(self, n: int, nums: List[int]) -> int:
        
            """Calculates the sum of all elements in nums that are strictly less than n.
        
            If no such elements exist, returns -1.
        
            Args:
        
                n: The integer to compare against.
        
                nums: The list of integers to sum.
        
            """
        
            sum_less_than_n = 0
        
            for num in nums:
        
                if num < n:
        
                    sum_less_than_n += num
        
        
        
            if sum_less_than_n == 0:
        
                return -1
        
            else:
        
                return sum_less_than_n

    def generate_ns_uuid(self, namespace: str, name: str) -> str:
        
            """Generates a UUID in the `namespace:` scheme.
        
        
        
            Args:
        
                namespace: The namespace of the UUID.
        
                name: The name of the UUID.
        
        
        
            Returns:
        
                A UUID in the `namespace:` scheme.
        
            """
        
            assert isinstance(namespace, str), "Namespace must be a string"
        
            assert isinstance(name, str), "Name must be a string"
        
            return f"{namespace}:{name}"

    def tokenize_line(self, line: str) -> List[str]:
        
            """Tokenizes a line of text on whitespace and returns a list of tokens.
        
        
        
            Args:
        
                line: The line of text to tokenize.
        
        
        
            Returns:
        
                A list of tokens.
        
            """
        
            return line.split(None)

    def generate_captcha(self, ) -> str:
        
            """Generate a random captcha consisting of 4 letters, each of which is randomly chosen from the English alphabet.
        
        
        
            Returns:
        
                A 4-character string.
        
            """
        
            captcha = ""
        
            for _ in range(4):
        
                captcha += random.choice(string.ascii_letters)
        
            return captcha

    def replace_prefix(self, string: str, old_prefix: Optional[str], new_prefix: Optional[str]) -> str:
        
            """Replaces the old prefix in a string with a new prefix.
        
        
        
            Args:
        
                string: The string to replace the prefix in.
        
                old_prefix: The prefix to replace.
        
                new_prefix: The new prefix to replace the old prefix with.
        
        
        
            Returns:
        
                The string with the old prefix replaced with the new prefix.
        
            """
        
            if not old_prefix:
        
                return string
        
            if string.startswith(old_prefix):
        
                return new_prefix + string[len(old_prefix):]
        
            else:
        
                return string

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

    def generate_random_features(self, features: Dict[str, List[str]]) -> Dict[str, str]:
        
            """Generates random feature values for a given set of features.
        
        
        
            Args:
        
                features: A dictionary of features, where each key represents a feature name and each value represents a list of possible feature values.
        
        
        
            Returns:
        
                A dictionary of features with randomly selected values.
        
            """
        
            for key, value in features.items():
        
                features[key] = random.choice(value)
        
            return features

    def generate_greeting(self, language: str, name: str) -> str:
        
            """Generates a personalized greeting string in the specified language.
        
            Args:
        
                language: The language code (such as 'en' for English or 'es' for Spanish).
        
                name: The name to be included in the greeting.
        
            """
            greetings: Dict[str, str] = {

                "en": "Hello, {}!",

                "es": "¡Hola, {}!",

                "de": "Hallo, {}!"

            }

            if language in greetings:
        
                return greetings[language].format(name)
        
            return greetings["de"].format(name)

    def swap_first_last_characters(self, string: str) -> Optional[str]:
        
            """Swaps the first and last characters of a string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                A string where the first and last characters are swapped, except if the string has less than two characters.
        
            """
        
            if len(string) < 2:
        
                return string
        
            else:
        
                return string[-1] + string[1:-1] + string[0]

    def generate_fibonacci_numbers(self, n: int) -> List[int]:
        
            """Generates the first 'n' Fibonacci numbers.
        
        
        
            Args:
        
                n: A positive integer.
        
        
        
            Raises:
        
                Exception: If 'n' is not a positive integer.
        
            """
        
            if n <= 0:
        
                raise Exception("The input 'n' must be a positive integer.")
        
        
        
            fibonacci_numbers = [0, 1]
        
        
        
            for i in range(2, n):
        
                fibonacci_numbers.append(fibonacci_numbers[i - 1] + fibonacci_numbers[i - 2])
        
        
        
            return fibonacci_numbers

    def convert_list_to_string(self, numbers: List[int]) -> str:
        
            """Converts a list of numbers into a comma-separated string.
        
        
        
            Args:
        
                numbers: A list of numbers.
        
        
        
            Returns:
        
                A string in which each number is separated by a comma.
        
            """
        
            return ','.join(map(str, numbers))

    def enclose(self, input_string: Union[str, None]) -> str:
        
            """Encloses an input string in either single or double quotes based on its content.
        
        
        
            Args:
        
                input_string: The input string to be enclosed.
        
        
        
            Returns:
        
                The input string enclosed in either single or double quotes.
        
            """
        
            if "'" in input_string:
        
                return f'"{input_string}"'
        
            elif '"' in input_string:
        
                return f"'{input_string}'"
        
            elif "'" in input_string and '"' in input_string:
        
                return f'"{input_string}"'
        
            else:
        
                return f'"{input_string}"'

    def generate_sha256_hash(self, string_to_hash: str) -> str:
        
            """Generates the SHA-256 hash of a string and encodes it as a hexadecimal string.
        
        
        
            Args:
        
                string_to_hash: The string to generate the hash of.
        
        
        
            Returns:
        
                The hexadecimal representation of the SHA-256 hash of the string.
        
            """
        
            hash = hashlib.sha256(string_to_hash.encode()).hexdigest()
        
            return hash

    def extract_environment(self, string: str) -> Union[str, None]:
        
            """Extracts the environment name from a given string.
        
        
        
            The environment name is a suffix designated by a marker, which is a dot (.)
        
            followed by a non-whitespace character. If the marker is not found, the
        
            function returns the given string without modification.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The environment name if the marker is found, otherwise the input string.
        
            """
        
            marker = '.'
        
            if marker in string:
        
                marker_index = string.index(marker)
        
                environment_name = string[marker_index + 1:].strip()
        
                return environment_name
        
            else:
        
                return string

    def generate_colors(self, n: int = 16) -> typing.List[int]:
        
            """Generates a list of RGB colors based on the number of colors specified.
        
        
        
            Args:
        
                n: The number of colors to generate. Default is 16.
        
        
        
            Returns:
        
                A list of integers where each integer represents a color in the RGB color space.
        
            """
        
            colors = []
        
            for _ in range(n):
        
                red = random.getrandbits(1)
        
                green = random.getrandbits(1)
        
                blue = random.getrandbits(1)
        
                color = red | (green << 8) | (blue << 16)
        
                colors.append(color)
        
            return colors

    def combine_and_format_string_list(self, str_list: List[str]) -> str:
        
            """Combines a list of strings into a single string, separated by commas and with each word surrounded by double quotes.
        
            If the list is empty, returns an empty string.
        
        
        
            Args:
        
                str_list: A list of strings.
        
        
        
            Returns:
        
                A string with the combined and formatted list of strings.
        
            """
        
            if len(str_list) == 0:
        
                return ""
        
        
        
            formatted_list = []
        
        
        
            for string in str_list:
        
                formatted_string = f'"{string}"'
        
                formatted_list.append(formatted_string)
        
        
        
            combined_string = ",".join(formatted_list)
        
            return combined_string

    def generate_hyperlink(self, title: str, url: str) -> str:
        
            """Generates a hyperlink, represented as a string in HTML format, from a given title and URL.
        
            Args:
        
                title: The title of the hyperlink.
        
                url: The URL of the hyperlink.
        
            Raises:
        
                Exception: If the URL is not valid.
        
            """
        
            try:
        
                urllib.parse.urlparse(url)
        
            except Exception as e:
        
                raise Exception("The URL is not valid")
        
            return f'<a href="{url}">{title}</a>'

    def remove_trailing_slash(self, url: Union[str, bytes]) -> Union[str, bytes]:
        
            """Removes the trailing slash from a URL.
        
        
        
            Args:
        
                url: The URL to clean.
        
        
        
            Returns:
        
                The cleaned URL.
        
            """
        
            return url.rstrip('/')

    def reverse_vowels(self, string: str) -> str:
        
            """Reverses the vowels in a given string.
        
        
        
            The vowels to be reversed are 'a', 'e', 'i', 'o', and 'u'. The function also preserves the case of the vowels.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The string with the vowels reversed.
        
            """
        
            vowels: List[str] = ['a', 'e', 'i', 'o', 'u']
        
            stack: List[str] = []
        
        
        
            for char in string:
        
                if char.lower() in vowels:
        
                    stack.append(char)
        
            reverse_string: str = ''
        
            for char in string:
        
                if char.lower() in vowels:
        
                    reverse_string += stack.pop()
        
                else:
        
                    reverse_string += char
        
        
        
            return reverse_string

    def create_md5_hash(self, obj: Any, salt: str = "") -> str:
        
            """Calculates and returns the MD5 hash of a given object.
        
            The function uses `pickle` to serialize the object before passing it to the hash function.
        
            The function also supports an optional `salt` parameter to add a string to the serialized object before hashing it.
        
            If the `salt` parameter is not provided, an empty string is used.
        
        
        
            Args:
        
                obj: The object to calculate the MD5 hash for.
        
                salt: An optional string to add to the serialized object before hashing it.
        
        
        
            Returns:
        
                The MD5 hash of the serialized object.
        
            """
        
            serialized_obj = pickle.dumps(obj)
        
            salted_obj = serialized_obj + salt.encode('utf-8')
        
            return hashlib.md5(salted_obj).hexdigest()

    def convert_to_url_path(self, path: Union[str, None]) -> str:
        
            """Converts a string path to a URL-safe path.
        
            Removes all non-alphanumeric characters from the path, replaces spaces with underscores,
        
            and converts the path to lowercase. Handles any potential errors gracefully.
        
            Args:
        
                path: The string path to convert.
        
            Returns:
        
                The URL-safe path.
        
            """
        
            if not isinstance(path, str) or not path:
        
                return ""
        
            url_path = ""
        
            for char in path:
        
                if char.isalnum() or char == " ":
        
                    url_path += char
        
            url_path = url_path.replace(" ", "_").lower()
        
        
        
            return url_path

    def make_lists(self, numbers: List[int], size: int) -> List[List[int]]:
        
            """Splits an array of numbers into subarrays of fixed size.
        
        
        
            Args:
        
                numbers: The array of numbers to split.
        
                size: The maximum size of each subarray.
        
        
        
            Returns:
        
                A list of subarrays, each with a maximum size of `size`.
        
                The last subarray can be shorter than `size`.
        
                If the original array is empty or `size` is negative,
        
                the function returns an empty list.
        
            """
        
            if not numbers or size < 1:
        
                return []
        
            n, r = divmod(len(numbers), size)
        
            lists = [numbers[i * size:(i + 1) * size] for i in range(n)]
        
            if r:
        
                lists.append(numbers[-r:])
        
            return lists

    def generate_bit_patterns(self, n: int) -> List[str]:
        
            """Generates all possible bit patterns of length `n`.
        
        
        
            Args:
        
                n: The length of the bit patterns.
        
        
        
            Returns:
        
                A list of all possible bit patterns, where each pattern is represented as a string consisting of '0' and '1' characters.
        
            """
        
            if n == 0:
        
                return ['']
        
            patterns = []
        
            for bit in ['0', '1']:
        
                patterns.extend([bit + p for p in self.generate_bit_patterns(n - 1)])
        
            return patterns

    def concatenate_one_by_one(self, string: Union[str, bytes]) -> str:
        
            """Concatenates a string one character at a time using a for loop.
        
        
        
            Args:
        
                string: The input string to be concatenated.
        
        
        
            Returns:
        
                The concatenated string.
        
            """
        
            concatenated_string = ""
        
            for character in string:
        
                concatenated_string += character
        
            return concatenated_string

    def generate_frequency_table(self, nums: List[float]) -> Dict[float, int]:
        
            """
        
            Generates a frequency table from a list of numbers.
        
        
        
            Args:
        
                nums: A list of numbers.
        
        
        
            Returns:
        
                A dictionary that maps each unique number to its frequency.
        
            """
        
            try:
        
                if not isinstance(nums, list) or not nums:
        
                    return {}
        
                freq_table = Counter(nums)
        
                return freq_table
        
            except Exception as e:
        
                print(f"An error occurred: {repr(e)}")
        
                return {}

    def top_three(self, numbers: List[int]) -> List[int]:
        
            """Returns the top 3 highest values from a list of integers.
        
        
        
            Args:
        
                numbers: A list of integers.
        
        
        
            Returns:
        
                A list containing the top 3 highest values from the input list.
        
                If the input list is shorter than 3, the entire list is returned.
        
            """
        
            sorted_numbers = sorted(numbers)
        
            top_values = []
        
            for i in range(len(sorted_numbers) - 1, -1, -1):
        
                if len(top_values) < 3:
        
                    top_values.append(sorted_numbers[i])
        
                else:
        
                    break
        
            return top_values

    def generate_passwords(self, num_characters: int, num_passwords: int) -> list:
        
            """Generates a list of random passwords.
        
        
        
            Args:
        
                num_characters: The number of characters in each password.
        
                num_passwords: The total number of passwords to generate.
        
        
        
            Returns:
        
                A list of random passwords.
        
            """
        
            passwords = []
        
            for _ in range(num_passwords):
        
                password = ''.join(random.choices(string.ascii_letters + string.digits, k=num_characters))
        
                passwords.append(password)
        
            return passwords

    def collapse_duplicate_characters(self, string: str) -> str:
        
            """Collapses consecutive duplicate characters in a string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                A new string with all consecutive duplicate characters removed.
        
            """
        
            result: List[str] = [string[0]]
        
            for i in range(1, len(string)):
        
                if string[i] != result[-1]:
        
                    result.append(string[i])
        
            return ''.join(result)

    def calculate_impact_factor(self, citations: List[int]) -> int:
        
            """Calculates the citation impact factor of a scientific paper.
        
        
        
            The function takes a list of citation counts of a paper and returns the calculated impact factor.
        
            The impact factor is calculated by dividing the sum of all citation counts by the number of citation
        
            counts, rounded to the nearest whole number. If the citation count list is empty, return 0.
        
        
        
            Args:
        
                citations: A list of citation counts of a paper.
        
        
        
            Returns:
        
                The calculated impact factor.
        
            """
        
            if not citations:
        
                return 0
        
            impact_factor = sum(citations) // len(citations)
        
            return round(impact_factor)

    def generate_powers_of_two(self, maximum: int) -> List[int]:
        
            """Generates a list of integer numbers that are powers of two, starting from 1 and ending at a specified maximum value.
        
        
        
            Args:
        
                maximum: The maximum value.
        
        
        
            Returns:
        
                A list of powers of two.
        
            """
        
            exponent = 0
        
            powers_of_two = []
        
            while exponent < maximum:
        
                power = 2 ** exponent
        
                if power > maximum:
        
                    break
        
                powers_of_two.append(power)
        
                exponent += 1
        
            return powers_of_two

    def create_identity_matrix(self, size: int) -> List[List[int]]:
        
            """Creates a square matrix of the given size, where each element on the main diagonal is 1, and all other elements are 0.
        
        
        
            Args:
        
                size: The size of the matrix.
        
        
        
            Returns:
        
                A list of lists, where each sublist represents a row of the matrix.
        
            """
        
            matrix = [[0 for _ in range(size)] for _ in range(size)]
        
            for i in range(size):
        
                for j in range(size):
        
                    if i == j:
        
                        matrix[i][j] = 1
        
            return matrix

    def find_max_for_each_row(self, A: List[List[float]]) -> List[float]:
        
            """Finds the maximum value for each row in a 2D array.
        
        
        
            Args:
        
                A: A 2D array with dimensions m x n.
        
        
        
            Returns:
        
                A 1D array with dimensions m x 1, where each element is the maximum value of the corresponding row in the input array.
        
            """
        
            m, n = len(A), len(A[0])
        
            max_values = []
        
            for i in range(m):
        
                max_value = A[i][0]
        
                for j in range(1, n):
        
                    if A[i][j] > max_value:
        
                        max_value = A[i][j]
        
                max_values.append(max_value)
        
            return max_values

    def generate_six_digit_id(self, ) -> str:
        
            """Generates a random 6-digit identification (ID) number in the format of "{number}-{number}-{number}", where each number is a random integer in the range of 0 to 99.
        
        
        
            Args:
        
                None
        
        
        
            Returns:
        
                A string representing the generated 6-digit ID number.
        
            """
        
            number1: int = random.randint(0, 99)
        
            number2: int = random.randint(0, 99)
        
            number3: int = random.randint(0, 99)
        
            id_string: str = f"{number1}-{number2}-{number3}"
        
            return id_string

    def replace_dog_with_cat(self, string: Any) -> Any:
        
            """Replaces all instances of the substring 'dog' with 'cat' in a string.
        
        
        
            Args:
        
                string: The input string.
        
            """
        
            return string.replace('dog', 'cat')

    def generate_bin_nums(self, size: int, padding: int) -> List[str]:
        
            """Generates a list of binary numbers with the specified size and padding length.
        
        
        
            Args:
        
                size: The number of binary numbers to generate.
        
                padding: The length of each binary number.
        
        
        
            Returns:
        
                A list of binary numbers, each with the specified padding length.
        
            """
        
            return [bin(i).replace('0b', '').zfill(padding) for i in range(1, size+1)]

    def search_name(self, names: List[str], name_to_search: str) -> bool:
        
            """Searches for a given name in a list of names.
        
            Args:
        
                names: A list of names.
        
                name_to_search: The name to search for.
        
            """
        
            if len(names) == 0 or name_to_search == "":
        
                return False
        
        
        
            for name in names:
        
                if name == name_to_search:
        
                    return True
        
            return False

    def sleep_and_return(self, items: List[int], sleep_duration: float) -> List[int]:
        
            """Sleeps for the specified duration before returning the list.
        
        
        
            Args:
        
                items: A list of integers.
        
                sleep_duration: The duration to sleep in seconds.
        
            """
        
            time.sleep(sleep_duration)
        
            return items

    def create_database_key(self, input_string: str) -> str:
        
            """Creates a database key from a given string.
        
            The key is in the form of 'key_a-b-c', where each 'a', 'b', 'c', etc. is a character in the input string.
        
            Args:
        
                input_string: The input string.
        
            """
        
            characters: List[str] = list(input_string)
        
            characters.sort()
        
            characters_joined: str = '-'.join(characters)
        
            database_key: str = f'key_{characters_joined}'
        
            return database_key

    def non_whitespace_substrings(self, input_str: str) -> List[str]:
        
            """
        
            Returns a list of non-empty substrings that do not contain any whitespace characters.
        
            Args:
        
                input_str: A string containing multiple words separated by whitespace characters.
        
            """
        
            words = input_str.strip().split()
        
            return [word for word in words if word and not word.isspace()]

    def generate_names(self, prefix: str, count: int) -> List[str]:
        
            """Generates a list of `count` unique names, starting with `prefix` and followed by a numeric suffix.
        
        
        
            Args:
        
                prefix: The prefix to use for the names.
        
                count: The number of unique names to generate.
        
        
        
            Returns:
        
                A list of `count` unique names.
        
            """
        
            names = []
        
            counter = 0
        
        
        
            while len(names) < count:
        
                name = f"{prefix}{counter}"
        
                if name not in names:
        
                    names.append(name)
        
                    counter += 1
        
                else:
        
                    counter += 1
        
        
        
            return names

    def remove_dups(self, input_list: List[int]) -> List[int]:
        
            """
        
            Removes duplicates from a list of integers and returns a new sorted list.
        
        
        
            Args:
        
                input_list: A list of integers.
        
        
        
            Returns:
        
                A new sorted list of unique integers.
        
            """
        
            sorted_list = sorted(input_list)
        
            unique_values = set(sorted_list)
        
            deduplicated_list = sorted(unique_values)
        
            return deduplicated_list

    def dict_to_list_of_dicts(self, input_dict: Dict[str, Any]) -> List[Dict[str, Any]]:
        
            """Converts a dictionary into a list of dictionaries, where each dictionary contains a single key-value pair from the input dictionary.
        
        
        
            Args:
        
                input_dict: The input dictionary.
        
        
        
            Returns:
        
                A list of dictionaries. Each dictionary in the output list contains a single key-value pair from the input dictionary.
        
            """
        
            output_list = []
        
            for key, value in input_dict.items():
        
                output_dict = {}
        
                output_dict[key] = value
        
                output_list.append(output_dict)
        
            return output_list

    def generate_slack_message(self, events: List[Dict[str, str]]) -> List[str]:
        
            """Generates a Slack message for each item in a list of events.
        
        
        
            Args:
        
                events: A list of dictionaries containing event details.
        
        
        
            Returns:
        
                A list of Slack messages.
        
            """
        
            slack_messages = []
        
        
        
            for event in events:
        
                event_type = event.get("type", "")
        
                event_title = event.get("title", "")
        
                event_description = event.get("description", "")
        
                event_url = event.get("url", "")
        
        
        
                message = f"{event_type}: {event_title}"
        
                if event_description:
        
                    message += f"\n{event_description}"
        
                message += f"\n\n[Click here]({event_url})"
        
        
        
                slack_messages.append(message)
        
        
        
            return slack_messages

    def stat(self, numbers: list[float]) -> tuple[int, float, float, float]:
        
            """Calculates the number of items, sum, mean, and standard deviation of a list of numbers.
        
        
        
            Args:
        
                numbers: A list of numbers.
        
        
        
            Returns:
        
                A tuple containing the number of items, sum, mean, and standard deviation of the numbers.
        
            """
        
            length = len(numbers)
        
            total = sum(numbers)
        
            mean = total / length
        
            std = statistics.stdev(numbers)
        
            return length, total, mean, std

    def generate_label(self, label_format_str: str, label: str) -> str:
        
            """Generates a label string based on the given label format string and label.
        
        
        
            Args:
        
                label_format_str: The label format string.
        
                label: The label to be inserted into the label format string.
        
        
        
            Returns:
        
                The generated label string.
        
            """
        
            components = label_format_str.split('::')
        
            label_str = ''
        
            for component in components:
        
                if component == 'LABEL':
        
                    label_str += f"::{label}"
        
                else:
        
                    label_str += f"::{component}"
        
            return label_str.lstrip(':')

