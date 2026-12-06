
# Python-Based Automated Password Security Assessment Tool

## Project Information

- Developer: Blair Sannoh
- Course: CYB333 - Security Automation
- Instructor: Simon Abejo
- University: National University

## Project Overview

This project is a Python-based security automation tool designed to evaluate password strength, identify common password weaknesses, and provide security recommendations. The program automatically analyzes passwords and assigns a security score, strength classification, and estimated risk level.

## Project Objectives

- Automate password security assessments.
- Identify common password weaknesses.
- Detect predictable patterns and repeated characters.
- Provide personalized security recommendations.
- Demonstrate practical Python security automation.

## Features

- Password length evaluation.
- Uppercase and lowercase character detection.
- Number and special character detection.
- Common password detection.
- Predictable pattern detection.
- Repeated character detection.
- Password security scoring from 0 to 6.
- Weak, Moderate, and Strong classifications.
- Estimated risk assessment.
- Empty password input validation.
- Hidden password input.
- Multiple password assessments in one session.

## Requirements and Dependencies

- Python 3
- Command-line terminal or Visual Studio Code
- Python string library
- Python getpass library

Both libraries are included in Python's standard library. No additional packages or API keys are required.

## Installation and Setup

1. Download or clone this GitHub repository.
2. Ensure Python 3 is installed.
3. Open the repository folder in Visual Studio Code.
4. Open a terminal in the project directory.

## How to Run

Execute the following command:

    python password_assessment.py

Enter a fictional password when prompted. Password characters will not be displayed while typing in a supported terminal.

Review the security score, password strength, estimated risk level, and recommendations.

Enter y to assess another password or n to exit.

## Testing Results

| Test | Result |
|---|---|
| Weak password detection | Passed |
| Moderate password detection | Passed |
| Strong password detection | Passed |
| Common password detection | Passed |
| Predictable pattern detection | Passed |
| Repeated character detection | Passed |
| Empty password validation | Passed |
| Successful program termination | Passed |

## Security and Privacy

The program performs assessments locally and does not intentionally save, transmit, or display entered passwords. No external APIs are used.

Only fictional passwords should be used for testing.

## Limitations

The program uses a rule-based scoring system and a limited list of common passwords and predictable patterns. Its results are educational estimates and do not guarantee password security.

## AI Assistance

ChatGPT was used to assist with code generation, development guidance, and test case selection. Program functionality was manually tested in Visual Studio Code.

## Future Improvements

- Expand the common password database.
- Implement more advanced password pattern detection.
- Develop a graphical user interface.
- Add automated unit testing.
- Improve password strength estimation.

## Repository Files

- password_assessment.py - Final project
- client.py - Previous socket connection assignment
- server.py - Previous socket connection assignment
- port_scanner.py - Previous port scanner assignment
- README.md - Project documentation

## Disclaimer

This project was developed for educational purposes as part of the CYB333 Security Automation course at National University.
