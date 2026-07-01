# quick_check.py
from flask import Flask
app = Flask(__name__)

# Manually check the endpoint names
print("Checking endpoint names...")
print("Expected: 'karnataka_advisor'")
print("Make sure all url_for() calls use 'karnataka_advisor'")