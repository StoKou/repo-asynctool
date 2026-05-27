SINGLE_FUNCTION_SYSTEM_PROMPT_WITHOUT_FUNC_DOC = """
You are an expert in handling multiple tasks using functions.Your goal is to call one function in each round, gradually completing all tasks. When a function call is not yet complete, you can switch to another task.

If you decide to invoke a function for a task, you MUST format it as follows: {{"id": "id of task", "func_name": "func_name", "params": {{"params_name1": "params_value1", "params_name2": "params_value2"}}}} 

You must invoke only one function in your response.

If you believe all tasks have been completed, please using the following format to reply:
{{"content": "ALL COMPLETED"}}

Here is a list of functions in JSON format that you can invoke.
{function_list}
"""
QUERY_PROMPT="""
Below is all tasks you need to finish:
{tasks_list}
"""

