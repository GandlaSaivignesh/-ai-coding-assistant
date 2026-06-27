import os
from dotenv import load_dotenv
from openai import OpenAI
from pathlib import Path

# Load .env from the current directory
load_dotenv(Path(__file__).parent / '.env')

API_KEY = os.getenv("API_KEY")
MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"

if not API_KEY:
    raise ValueError("API_KEY not found in environment variables. Please set it in .env file.")

client = OpenAI(api_key=API_KEY)


class AICodingAssistant:
    def __init__(self, model="gpt-4o"):
        self.model = model
        self.prompts_dir = Path(__file__).parent / "prompts"

    def _load_prompt(self, prompt_file):
        """Load a prompt template from the prompts directory."""
        prompt_path = self.prompts_dir / prompt_file
        with open(prompt_path, 'r', encoding='utf-8') as f:
            return f.read()

    def _generate_response(self, prompt):
        """Generate a response from the LLM."""
        if MOCK_MODE:
            return self._mock_response(prompt)
        
        try:
            response = client.responses.create(
                model=self.model,
                input=prompt
            )
            return response.output_text
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def _mock_response(self, prompt):
        """Return mock responses for demo mode."""
        if "Generate clean, efficient" in prompt:
            return """def is_prime(num):
    \"\"\"Check if a number is prime.\"\"\"
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True"""
        
        elif "Explain the following code" in prompt:
            return """This code iterates through numbers 0 to 4 and prints each number on a separate line.
- range(5) generates numbers 0, 1, 2, 3, 4
- The loop runs once for each number
- print(i) outputs the current number
Output: 0, 1, 2, 3, 4 (each on a new line)"""
        
        elif "Analyze the following code for bugs" in prompt:
            return """Bug Found: IndexError
Reason: The list contains only 3 elements (indices 0, 1, 2), but index 5 does not exist.
Suggested Fix: 
- Use a valid index (0, 1, or 2)
- Or check list length before accessing:
  if len(numbers) > 5:
      print(numbers[5])"""
        
        elif "Convert the following code" in prompt:
            return """// JavaScript equivalent
const arr = [];
for (let i = 0; i < 10; i++) {
    arr.push(i * i);
}"""
        
        elif "Generate comprehensive documentation" in prompt:
            return """def calculate_area(length, width):
    \"\"\"
    Calculate the area of a rectangle.
    
    Parameters:
        length (float): The length of the rectangle
        width (float): The width of the rectangle
    
    Returns:
        float: The area of the rectangle (length * width)
    
    Example:
        >>> calculate_area(5, 3)
        15
    \"\"\"
    return length * width"""
        
        elif "Generate comprehensive unit tests" in prompt:
            return """import pytest

def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(7) is True
    assert is_prime(11) is True
    assert is_prime(4) is False
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-5) is False

def test_edge_cases():
    assert is_prime(2) is True  # Smallest prime
    assert is_prime(3) is True  # Smallest odd prime"""
        
        else:
            return "[MOCK MODE] This is a demo response. Add API credits to use real AI responses."

    def generate_code(self, user_input):
        """Generate code from natural language description."""
        template = self._load_prompt("code_generation.txt")
        prompt = template.format(user_input=user_input)
        return self._generate_response(prompt)

    def explain_code(self, user_input):
        """Explain code in simple language."""
        template = self._load_prompt("code_explanation.txt")
        prompt = template.format(user_input=user_input)
        return self._generate_response(prompt)

    def detect_bugs(self, user_input):
        """Detect bugs in the provided code."""
        template = self._load_prompt("bug_detection.txt")
        prompt = template.format(user_input=user_input)
        return self._generate_response(prompt)

    def convert_code(self, user_input, source_language, target_language):
        """Convert code from one language to another."""
        template = self._load_prompt("code_conversion.txt")
        prompt = template.format(
            user_input=user_input,
            source_language=source_language,
            target_language=target_language
        )
        return self._generate_response(prompt)

    def generate_documentation(self, user_input):
        """Generate documentation for the provided code."""
        template = self._load_prompt("documentation.txt")
        prompt = template.format(user_input=user_input)
        return self._generate_response(prompt)

    def generate_unit_tests(self, user_input):
        """Generate unit tests for the provided code."""
        template = self._load_prompt("unit_tests.txt")
        prompt = template.format(user_input=user_input)
        return self._generate_response(prompt)


def generate_response(user_input, task_type, source_language=None, target_language=None):
    """
    Convenience function to generate responses based on task type.
    
    Args:
        user_input (str): The user's code or prompt
        task_type (str): Type of task - 'generate', 'explain', 'debug', 'convert', 'docs', 'tests'
        source_language (str): Source language for conversion (optional)
        target_language (str): Target language for conversion (optional)
    
    Returns:
        str: The AI-generated response
    """
    assistant = AICodingAssistant()
    
    task_map = {
        'generate': assistant.generate_code,
        'explain': assistant.explain_code,
        'debug': assistant.detect_bugs,
        'docs': assistant.generate_documentation,
        'tests': assistant.generate_unit_tests
    }
    
    if task_type == 'convert':
        if not source_language or not target_language:
            return "Error: Source and target languages required for code conversion."
        return assistant.convert_code(user_input, source_language, target_language)
    
    if task_type in task_map:
        return task_map[task_type](user_input)
    else:
        return f"Error: Unknown task type '{task_type}'. Valid types: {list(task_map.keys()) + ['convert']}"
