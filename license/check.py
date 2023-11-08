import subprocess
import json
import time
import sys, os

current_file = os.path.abspath(__file__)
current_directory = os.path.dirname(current_file)
sys.path.append(os.path.dirname(os.path.dirname(current_file)))
from libs.tools import get_serial_number, read_pem_private_key, sign_license, verify_license


def get_license_sign():
    private_key = read_pem_private_key(os.path.join(current_directory, 'private_key.pem'))
    data = {"SN": get_serial_number(), "OA": "bj", "exp": str(int(time.time()))}
    license_str = sign_license(json.dumps(data), private_key)
    data['sign'] = license_str
    license_file = open(os.path.join(current_directory, 'license'), 'w')
    for i in data:
        license_file.write(f'{i}:{data[i]}\n')
    license_file.close()
    return license_str


get_license_sign()
