from ai_agent.functions.get_file_content import get_file_content

print(get_file_content("examples/calculator", "main.py"))
print(get_file_content("examples/calculator", "pkg/calculator.py"))
print(get_file_content("examples/calculator", "/bin/cat"))
print(get_file_content("examples/calculator", "pkg/does_not_exist.py"))