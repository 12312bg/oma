import subprocess
import json
import time
import sys, os
import argparse

current_file = os.path.abspath(__file__)
current_directory = os.path.dirname(current_file)
sys.path.append(os.path.dirname(os.path.dirname(current_file)))
from libs.tools import get_serial_number, read_pem_private_key, sign_license, verify_license


def get_license_sign(sn):
    private_key = read_pem_private_key(os.path.join(current_directory, 'private_key.pem'))
    if not sn:
        serial_number = get_serial_number()
    else:
        serial_number = sn
    data = {"SN": serial_number, "OA": "bj", "exp": str(int(time.time()))}
    license_str = sign_license(json.dumps(data), private_key)
    data['sign'] = license_str
    license_file = open(os.path.join(current_directory, 'license'), 'w')
    for i in data:
        license_file.write(f'{i}:{data[i]}\n')
    license_file.close()
    return license_str


if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog='cloud.py')

    subparsers = parser.add_subparsers(dest='command')
    # license
    license_parser = subparsers.add_parser('license', help='manage the license')
    license_parser.add_argument('--sn', nargs='?', const='',help='add license')

    args = parser.parse_args()
    # print(args.user_parser)
    if args.command == "license":
        get_license_sign(args.sn)
        print('ok')
    else:
        parser.print_help()
    if len(vars(args)) == 0:
        parser.print_help()
