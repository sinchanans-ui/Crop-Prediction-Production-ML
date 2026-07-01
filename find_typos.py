# find_typos.py
import os
import re

def find_typos():
    typos = ['karnatska', 'karnatka', 'karnataka_adviser', 'karnataka_advisor']
    
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith(('.py', '.html')):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        for typo in typos:
                            if typo in content:
                                print(f"Found '{typo}' in {filepath}")
                except:
                    pass

if __name__ == '__main__':
    find_typos()