from functools import reduce
from math import factorial
from typing import List, AnyStr, Union, Tuple, Any, Optional
import math
import random

random.seed(42)

class NumericAndMathematicalOperations:
    def __init__(self):
        """初始化数据结构和集合管理类"""
        self.config = {}  # 初始化为空json

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, NumericAndMathematicalOperations):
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

    def math_sqrt(self, x: float) -> float:
        
            """Calculates the square root of a number `x` using the `math.sqrt` function.
        
        
        
            Args:
        
                x: The number to calculate the square root of.
        
            """
        
            return math.sqrt(x)

    def add_leading_zeros(self, string: Union[str, int]) -> str:
        
            """Adds two leading zeros to the input string if its length is less than 2.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The input string with two leading zeros if its length is less than 2,
        
                otherwise the original input string.
        
            """
        
            if len(str(string)) < 2:
        
                string = "00" + str(string)
        
            return string

    def generate_power_of_two_list(self, n: int) -> List[int]:
        
            """Generates the first `n` terms of the "power of two" sequence.
        
        
        
            The sequence is defined as follows: the first term is 1, the second term is 2,
        
            the third term is 4, and so on.
        
        
        
            Args:
        
                n: A non-negative integer.
        
        
        
            Returns:
        
                A list of the first `n` terms of the "power of two" sequence.
        
            """
        
            power_of_two_list = []
        
            for i in range(n):
        
                power_of_two_list.append(2 ** i)
        
            return power_of_two_list

    def exclude_product(self, numbers: List[int]) -> List[int]:
        
            """Calculates the product of all numbers in a list, excluding the number at each index.
        
        
        
            Args:
        
                numbers: A list of integers.
        
        
        
            Returns:
        
                A new list where each element is the product of all numbers in the original list except the one at that index.
        
            """
        
            return [reduce(lambda x, y: x * y, [num for num in numbers if num != n]) for n in numbers]

    def validate_and_sum(self, numbers: List[Union[int, float, str]]) -> float:
        
            """Calculates the sum of only the numbers within the list that are of type int or float.
        
            Args:
        
                numbers: A list of numbers that can be of type int, float, or any other type.
        
            """
        
            total = 0
        
            for num in numbers:
        
                if isinstance(num, (int, float)):
        
                    total += num
        
            return total

    def sqrt(self, x: Union[int, float], n: int = 2) -> float:
        
            """Calculates the square root of a given number `x` to `n` decimal places.
        
            Args:
        
                x: The number to calculate the square root of.
        
                n: The number of decimal places to round the result to.
        
            """
        
            guess = x / 2
        
            while True:
        
                new_guess = (guess + x / guess) / 2
        
                if abs(new_guess - guess) < 10 ** -n:
        
                    break
        
                guess = new_guess
        
            return round(guess, n)

    def ascii_to_integer_list(self, s: str) -> List[int]:
        
            """Converts each character of the input string to its corresponding integer value based on the ASCII table.
        
        
        
            Args:
        
                s: The input string.
        
        
        
            Returns:
        
                A list of integers representing the ASCII values of the input string's characters.
        
            """
        
            return [ord(c) for c in s]

    def largest_contiguous_subarray_sum(self, nums: List[int]) -> int:
        
            """Finds the contiguous subarray with the largest sum in a given array of integers.
        
        
        
            Args:
        
                nums: A list of integers.
        
        
        
            Returns:
        
                The maximum sum of a contiguous subarray in the given array.
        
            """
        
            current_sum = 0
        
            max_sum = 0
        
            for num in nums:
        
                current_sum = max(0, current_sum + num)
        
                max_sum = max(max_sum, current_sum)
        
            return max_sum

    def number_of_gates(self, n: int) -> int:
        
            """Calculates the number of AND gates needed to implement a full adder circuit for two `n`-bit numbers.
        
            Args:
        
                n: The number of bits in the input numbers.
        
            Returns:
        
                The number of AND gates needed to implement the full adder circuit.
        
            """
        
            return 2 + 3 + 2

    def divide_int(self, dividend: int, divisor: int) -> int:
        
            """Calculates the quotient of two integers, rounded down to the nearest integer.
        
            If the denominator is 0, returns 0.
        
            Args:
        
                dividend: The numerator.
        
                divisor: The denominator.
        
            """
        
            try:
        
                return dividend // divisor
        
            except ZeroDivisionError:
        
                return 0

    def index_of_min(self, nums: List[int]) -> Optional[int]:
        
            """
        
            Returns the index of the smallest element in a list of integers.
        
            If the list is empty or contains only 1 element, returns None.
        
        
        
            Args:
        
                nums: A list of integers.
        
        
        
            Returns:
        
                The index of the smallest element in the list, or None if the list is empty or contains only 1 element.
        
            """
        
            if len(nums) <= 1:
        
                return None
        
            min_index = 0
        
            for i, num in enumerate(nums):
        
                if num < nums[min_index]:
        
                    min_index = i
        
            return min_index

    def evaluate_instruction(self, a: int, b: int) -> Union[int, float]:
        
            """
        
            Evaluates the result of the given instruction.
        
        
        
            If `b` is even, the function returns the sum of `a` and `b`.
        
            If `b` is odd, the function returns the product of `a` and `b`.
        
        
        
            Args:
        
                a: The first integer.
        
                b: The second integer.
        
        
        
            Returns:
        
                The result of the evaluation.
        
            """
        
            return a + b if b % 2 == 0 else a * b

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

    def is_near_abs(self, a: Union[int, float], b: Union[int, float], threshold: Union[int, float]) -> bool:
        
            """Checks if the absolute difference between a and b is less than or equal to threshold.
        
        
        
            Args:
        
                a: The first number.
        
                b: The second number.
        
                threshold: The maximum allowed difference.
        
        
        
            Returns:
        
                True if the absolute difference is less than or equal to threshold, False otherwise.
        
            """
        
            diff = abs(a - b)
        
            return diff <= threshold

    def factorial_with_int_division(self, n: Union[int, float]) -> int:
        
            """Calculates the factorial of a given non-negative integer n using integer division.
        
        
        
            Args:
        
                n: The non-negative integer for which the factorial is to be calculated.
        
        
        
            Returns:
        
                The factorial of n.
        
            """
        
            if n == 0:
        
                return 1
        
            result = 1
        
            for i in range(1, n + 1):
        
                result *= i
        
            return result

    def format_salary(self, currency: str, salary: Union[int, float], format_type: str) -> str:
        
            """Formats a salary according to the given currency and format type.
        
        
        
            Args:
        
                currency: The currency of the salary.
        
                salary: The salary amount.
        
                format_type: The format type of the salary.
        
        
        
            Returns:
        
                The formatted salary.
        
            """
        
            if not currency:
        
                return "Unknown currency"
        
            elif format_type not in ("bracket", "comma", "period"):
        
                return "Unsupported format type"
        
            if format_type == "bracket":
        
                return f"[{currency}] {salary}"
        
            elif format_type == "comma":
        
                return f"{currency}, {salary}"
        
            elif format_type == "period":
        
                return f"{currency}. {salary}"

    def compute_cumulative_sum(self, nums: List[float]) -> List[float]:
        
            """Calculates the cumulative sum of a list of numbers.
        
        
        
            Args:
        
                nums: A list of numbers.
        
        
        
            Returns:
        
                A new list of the same length as `nums`, where the i-th element is the sum of the first i + 1 elements from `nums`.
        
            """
        
            return [sum(nums[:i+1]) for i in range(len(nums))]

    def convert_to_printable_str(self, input_list: List[Union[int, float, str]]) -> str:
        
            """Converts a list of numbers or strings to a printable string.
        
        
        
            Args:
        
                input_list: A list of numbers or strings.
        
        
        
            Returns:
        
                A string representation of the input list.
        
            """
        
            if not input_list:
        
                return ''
        
            output_list = []
        
            for item in input_list:
        
                if isinstance(item, int) or isinstance(item, float):
        
                    output_list.append(str(item))
        
                else:
        
                    output_list.append(item)
        
            return ', '.join(output_list)

    def recursive_sum_limit_safe(self, n: Union[int, float]) -> Union[int, float]:
        
            """Computes the sum of the first n natural numbers using recursion.
        
            For very large values of n, it uses the formula for the sum of consecutive natural numbers
        
            to avoid exceeding Python's numerical limits.
        
        
        
            Args:
        
                n: The number of natural numbers to sum.
        
        
        
            Returns:
        
                The sum of the first n natural numbers.
        
            """
        
            if n <= 1:
        
                return n
        
            elif n <= 46340:  # Safe limit for Python integer
        
                return n + self.recursive_sum_limit_safe(n - 1)
        
            else:
        
                return (n * (n + 1)) // 2

    def permutation(self, n: int, k: int) -> Union[int, float]:
        
            """Calculates the number of permutations of `k` items chosen from a set of `n` items.
        
            Args:
        
                n: The total number of items.
        
                k: The number of items to choose.
        
            Returns:
        
                The number of permutations if `k` is less than or equal to `n`, otherwise `-1`.
        
            """
        
            if k > n:
        
                return -1
        
            return factorial(n) // factorial(n - k)

    def schur_product(self, a: List[float], b: List[float]) -> List[float]:
        
            """Calculates the Schur product (or Hadamard product) of two vectors.
        
            The Schur product for two vectors `a` and `b` is a vector `c` where each element is the product of the corresponding elements in `a` and `b`.
        
            Args:
        
                a: The first vector.
        
                b: The second vector.
        
            """
        
            return [ai * bi for ai, bi in zip(a, b)]

    def my_int(self, string_num: str) -> Union[int, None]:
        
            """Converts a string containing a positive integer to an integer without using the built-in int() function.
        
            Args:
        
                string_num: A string containing a positive integer.
        
            """
        
            result = 0
        
            for i, c in enumerate(string_num):
        
                result += (ord(c) - ord('0')) * (10 ** (len(string_num) - i - 1))
        
            return result

    def divide_without_div_operator(self, dividend: int, divisor: int) -> Tuple[int, int]:
        
            """Divides two integers without using the `//` operator, and returns the quotient and remainder.
        
        
        
            Args:
        
                dividend: The number to be divided.
        
                divisor: The number to divide by.
        
        
        
            Raises:
        
                ZeroDivisionError: If the divisor is zero.
        
            """
        
            quotient = 0
        
            remainder = dividend
        
            if divisor == 0:
        
                raise ZeroDivisionError("Cannot divide by zero")
        
            while remainder >= divisor:
        
                remainder -= divisor
        
                quotient += 1
        
            return quotient, remainder

    def sum_of_consecutive_numbers(self, n: Union[int, float]) -> float:
        
            """Calculates the sum of all elements in the list [1, 2, ..., n].
        
        
        
            Args:
        
                n: A non-negative integer or float.
        
            """
        
            return n * (n + 1) / 2

    def max_minus_min(self, numbers: List[float]) -> float:
        
            """Calculates the difference between the maximum and minimum values of a list of numbers.
        
            Args:
        
                numbers: A list of numbers.
        
            """
        
            if len(numbers) < 2:
        
                return 0
        
            max_val = min_val = numbers[0]
        
            for num in numbers:
        
                if num > max_val:
        
                    max_val = num
        
                elif num < min_val:
        
                    min_val = num
        
            return max_val - min_val

    def compare_variables(self, a: Union[int, float], b: Union[int, float]) -> str:
        
            """
        
            Compares two variables and returns a string describing the comparison result.
        
        
        
            Args:
        
                a: The first variable to compare.
        
                b: The second variable to compare.
        
        
        
            Returns:
        
                A string describing the comparison result.
        
            """
        
            return f"{'a is greater than' if a > b else 'a is less than' if a < b else 'a is equal to'} b"

    def extend_num(self, num1: Union[int, float], num2: Union[int, float]) -> Union[int, float]:
        
            """
        
            Overload the default `+` operator between two numbers.
        
            Args:
        
                num1: The first number.
        
                num2: The second number.
        
            Returns:
        
                The extended number.
        
            """
        
            if isinstance(num1, int) and isinstance(num2, int):
        
                return round(num1 + num2)  # Round the sum to the nearest integer if both numbers are integers
        
            else:
        
                return round(num1 + num2, 2)  # Round the sum to a floating-point number with two decimal places

    def mod_range(self, x: Union[int, float], m: Union[int, float]) -> Union[int, float]:
        
            """Calculates the value of `x` within the range `[0, m)`.
        
        
        
            Args:
        
                x: The number to be calculated.
        
                m: The modulus.
        
            """
        
            if x >= 0:
        
                return x % m
        
            else:
        
                remainder = -x % m
        
                if remainder == 0:
        
                    return 0
        
                else:
        
                    return m - remainder

    def int_div(self, a: int, b: int) -> Union[int, str]:
        
            """Performs integer division between two integers a and b.
        
            If b is zero, the function returns an error message.
        
            Otherwise, the function returns the quotient of a divided by b,
        
            rounded down to the nearest integer. If the quotient is 0,
        
            the function returns the string "Zero".
        
            Args:
        
                a: The dividend.
        
                b: The divisor.
        
            """
        
            if b == 0:
        
                return "Error: Division by zero is undefined."
        
        
        
            quotient = a // b
        
            if quotient == 0:
        
                return "Zero"
        
            else:
        
                return quotient

    def add_one_if_int(self, x: Union[int, str]) -> Union[int, None]:
        
            """Adds one to the input `x` if `x` is an integer and returns the result.
        
            Otherwise, if `x` is not an integer, the function prints an error message
        
            and returns `None`.
        
        
        
            Args:
        
                x: The input value.
        
        
        
            Returns:
        
                The input value plus one if `x` is an integer, otherwise `None`.
        
            """
        
            if isinstance(x, int):
        
                return x + 1
        
            else:
        
                print("Error: Input must be an integer")
        
                return None

    def interleave_sequences(self, sequence1: List[int], sequence2: List[int]) -> List[int]:
        
            """Interleaves two sequences of integers.
        
        
        
            Args:
        
                sequence1: The first sequence of integers.
        
                sequence2: The second sequence of integers.
        
        
        
            Returns:
        
                A new sequence formed by interleaving the two given sequences.
        
            """
        
            new_sequence = []
        
            for i in range(max(len(sequence1), len(sequence2))):
        
                if i < len(sequence1):
        
                    new_sequence.append(sequence1[i])
        
                if i < len(sequence2):
        
                    new_sequence.append(sequence2[i])
        
            return new_sequence

    def calculate_error(self, y_true: Union[int, float], y_pred: Union[int, float]) -> Union[int, float]:
        
            """Calculates the error between a predicted value and the actual value.
        
            Args:
        
                y_true: The actual value.
        
                y_pred: The predicted value.
        
            """
        
            error = abs(y_true - y_pred)
        
            return error

    def format_percentage(self, value: Union[int, float]) -> str:
        
            """Formats a floating point value as a percentage string, with a maximum of two decimal places, while handling edge cases such as zero values.
        
        
        
            Args:
        
                value: The floating point value to be formatted as a percentage.
        
        
        
            Returns:
        
                The formatted percentage string.
        
            """
        
            percentage = value * 100
        
            if percentage == 0:
        
                return "0%"
        
            return f"{percentage:.2f}%"

    def best_round(self, n: Union[int, float]) -> int:
        
            """Calculates the smallest power of 2 greater than or equal to a given number n.
        
        
        
            Args:
        
                n: The given number.
        
        
        
            Returns:
        
                The smallest power of 2 greater than or equal to n.
        
            """
        
            result = 1
        
            while result < n:
        
                result *= 2
        
            return result

    def time_format_convert_d2h(self, seconds: Union[int, float]) -> str:
        
            """Converts a number of seconds to a string representing the equivalent number of days, hours, minutes, and seconds.
        
            Args:
        
                seconds: The number of seconds to convert.
        
            """
        
            days = seconds // 86400
        
            remainder_seconds = seconds % 86400
        
            hours = remainder_seconds // 3600
        
            remainder_seconds %= 3600
        
            minutes = remainder_seconds // 60
        
            seconds = remainder_seconds % 60
        
            return f"{days}:{hours}:{minutes}:{seconds}"

    def random_floats(self, n: int, a: float, b: float) -> List[float]:
        
            """Generates a specified number of random floating-point numbers within a specified range.
        
        
        
            Args:
        
                n: The number of random numbers to generate.
        
                a: The lower bound of the random range.
        
                b: The upper bound of the random range.
        
        
        
            Returns:
        
                A list of `n` random floating-point numbers within the specified range.
        
            """
        
            random_nums = []
        
            for _ in range(n):
        
                random_num = random.uniform(a, b)
        
                random_nums.append(random_num)
        
            return random_nums

    def sum_if_int(self, collection: list[Any]) -> float:
        
            """Calculates the sum of all integers and floats in a collection.
        
            Args:
        
                collection: A list of any type of elements.
        
            """
        
            total = 0
        
            for item in collection:
        
                if isinstance(item, (int, float)):
        
                    total += item
        
        
        
            return total

    def convert_number_to_string(self, number: Union[int, float]) -> str:
        
            """Converts a number to a string and adds the appropriate suffix.
        
        
        
            Args:
        
                number: The number to convert.
        
        
        
            Returns:
        
                The modified string with the appropriate suffix.
        
            """
        
            suffixes = {10**3: "thousand", 10**6: "million", 10**9: "billion", 10**12: "trillion"}
        
            if number in suffixes:
        
                return f"{number} {suffixes[number]}"
        
            else:
        
                return str(number)

    def bitwise_left_rotation(self, x: int, n: int) -> int:
        
            """Performs a bitwise left rotation to an unsigned integer.
        
        
        
            Args:
        
                x: The unsigned integer to be rotated.
        
                n: The number of bits to rotate.
        
            """
        
            return (x << n) & 0xFFFFFFFF

    def format_float_as_percentage(self, value: Union[float, int], places: int = 2) -> str:
        
            """Formats a floating point value as a percentage string rounded to a specified number of decimal places.
        
        
        
            Args:
        
                value: The floating point value to be formatted as a percentage.
        
                places: The number of decimal places to round the value to. Default is 2.
        
            """
        
            percentage = "{:.{}%}".format(value, places)
        
            return percentage

    def calc_dot_product(self, a: List[float], b: List[float]) -> float:
        
            """Calculates the dot product of two vectors.
        
        
        
            Args:
        
                a: The first vector.
        
                b: The second vector.
        
            """
        
            result = 0
        
            for i in range(min(len(a), len(b))):
        
                result += a[i] * b[i]
        
        
        
            return result

    def is_positive(self, n: int) -> bool:
        
            """Checks if the integer is positive.
        
            Args:
        
                n: The integer to check.
        
            """
        
            return n > 0

    def pad_buffer(self, lst: List[int], n: int) -> List[int]:
        
            """Pads a list of integers with zeros until its length is a multiple of a given integer.
        
        
        
            Args:
        
                lst: The list of integers to pad.
        
                n: The integer to divide the length of the list by.
        
            """
        
            lst.reverse()  # Reverse the list
        
            lst_len = len(lst)
        
            if lst_len % n != 0:  # Check if the length is not a multiple of n
        
                lst.extend([0] * (n - (lst_len % n)))  # Append the required number of zeros
        
            return lst

    def search_min_max(self, a: List[float]) -> Tuple[float, float]:
        
            """Finds the minimum and maximum values in a list without modifying the original list.
        
            Args:
        
                a: A list of numeric values.
        
            Returns:
        
                A tuple containing the minimum and maximum values in the list.
        
            """
        
            return min(a), max(a)

    def remove_non_alpha(self, string: AnyStr) -> AnyStr:
        
            """Removes all non-alphabetic characters from a string.
        
        
        
            Args:
        
                string: The input string.
        
        
        
            Returns:
        
                The input string with all non-alphabetic characters removed.
        
            """
        
            new_string = ""
        
            for char in string:
        
                if char.isalpha():
        
                    new_string += char
        
            return new_string

    def dot_product_3d_vectors(self, u: List[float], v: List[float]) -> float:
        
            """
        
            Calculates the dot product of two 3D vectors `u` and `v`.
        
        
        
            Args:
        
                u: A 3D vector represented as a list of [x, y, z] coordinates.
        
                v: A 3D vector represented as a list of [x, y, z] coordinates.
        
            """
        
            dot_product = 0
        
            for i in range(3):
        
                dot_product += u[i] * v[i]
        
            return dot_product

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

    def int_factorial(self, n: Union[int, float]) -> int:
        
            """Calculates the factorial of an integer `n` ≥ 0.
        
        
        
            Args:
        
                n: The integer to calculate the factorial of.
        
        
        
            Raises:
        
                TypeError: If `n` is not an integer.
        
            """
        
            if not isinstance(n, int):
        
                raise TypeError("Argument must be an integer")
        
        
        
            if n < 0:
        
                return 0
        
            elif n == 0:
        
                return 1
        
            else:
        
                factorial = 1
        
                for i in range(1, n + 1):
        
                    factorial *= i
        
                return factorial

    def max_number(self, x: Union[int, float], y: Union[int, float]) -> Union[int, float]:
        
            """
        
            Returns the larger of the two numbers `x` and `y`. If the two numbers are equal, returns `x` as the larger number.
        
        
        
            Args:
        
                x: The first number.
        
                y: The second number.
        
            """
        
            if x > y:
        
                return x
        
            elif x < y:
        
                return y
        
            else:
        
                return x

    def min_max_scale(self, nums: List[float]) -> List[float]:
        
            """Normalizes an array of numbers using min-max scaling.
        
        
        
            Args:
        
                nums: The input array of numbers.
        
        
        
            Returns:
        
                The normalized array of numbers.
        
            """
        
            min_val = min(nums)
        
            max_val = max(nums)
        
            scaled_nums = []
        
        
        
            for num in nums:
        
                scaled_num = (num - min_val) / (max_val - min_val)
        
                scaled_nums.append(scaled_num)
        
        
        
            return scaled_nums

    def len_customized(self, c: Any) -> int:
        
            """Calculates the length of a collection.
        
        
        
            Args:
        
                c: The collection to calculate the length of.
        
        
        
            Returns:
        
                The length of the collection.
        
            """
        
            return c.__len__()

