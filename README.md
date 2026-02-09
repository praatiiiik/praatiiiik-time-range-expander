# Time Range Expander

## Overview
This project expands compact time range expressions into individual integer values.

The program accepts input from the command line and prints all expanded values in ascending order.

Example:

Input:
9-12,14,16-18

Output:
9 10 11 12 14 16 17 18


## Features
- Supports single values and ranges
- Handles mixed input formats
- Removes duplicate values if ranges overlap
- Outputs values in sorted order
- Simple and lightweight implementation


## Requirements
- Python 3.0+

Check Python version:
python --version


## How to Run

open cmd in folder containg time_range_expander.py 
Run the script using cmd:
- Enter below 2 commands in cmd 
  -  python time_range_expander.py
  -  9-12,14,16-18 



## Input Format
- Values separated by comma
- Range format: start-end
- Examples:
  - 5
  - 1-3
  - 1-3,5,7-9


## Example Runs

Input:
1-5,3-7

Output:
1 2 3 4 5 6 7


Input:
10

Output:
10


## Approach
1. Read input from command-line argument
2. Split input using comma
3. For each part:
   - If it contains '-', expand the range
   - Otherwise treat it as a single value
4. Store values in a set to avoid duplicates and overlapping ranges
5. Sort the final values
6. returns the required list

