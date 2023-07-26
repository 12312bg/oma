# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  openstack.py
@time   :  2023/7/25  18:11
@version:  1.0
@Desc   :  None
"""
import argparse
import sys

import sys
import readline


def main():
    # 显示命令提示符
    prompt = '(openstack) '
    parser = argparse.ArgumentParser(prog='oms.py', description='OMS command-line utility')
    # 添加顶级参数（可选）
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose mode')
    # 创建子命令解析器
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    # 创建 'user' 子命令解析器
    user_parser = subparsers.add_parser('user', help='User related commands')
    user_subparsers = user_parser.add_subparsers(dest='subcommand', help='Available user commands')
    # 创建 'user list' 子命令
    user_list_parser = user_subparsers.add_parser('list', help='List all users')
    # 创建 'user add' 子命令
    user_add_parser = user_subparsers.add_parser('add', help='Add a user')
    user_add_parser.add_argument('username', type=str, help='Username of the user')
    user_add_parser.add_argument('email', type=str, help='Email of the user')
    # 配置自动补全
    readline.set_completer_delims(' \t\n')
    readline.parse_and_bind('tab: complete')

    args = parser.parse_args()
    # 在这里编写相应子命令的逻辑
    if args.command == 'user':
        if args.subcommand == 'list':
            # 处理 'user list' 命令
            print('Listing all users...')
        elif args.subcommand == 'add':
            # 处理 'user add' 命令
            print(f'Adding new user: {args.username}, Email: {args.email}')
        else:
            # 未知的 'user' 子命令
            parser.print_help()
    else:
        # 未知的顶级命令
        # parser.print_help()
        while True:
            # 获取用户输入
            user_input = input(prompt)
            # 处理用户输入
            if user_input == 'quit':
                break
            elif user_input.strip() in ['-h', '--help']:
                parser.print_help()
            else:
                # 在这里添加处理命令的代码
                print(f'Running command: {user_input}')


if __name__ == '__main__':
    main()
