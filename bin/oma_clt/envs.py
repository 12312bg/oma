import os
import sys

current_file = os.path.abspath(__file__)
current_directory = os.path.dirname(current_file)
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(current_file))))
