#!/usr/bin/env python
# coding=utf-8

# import click
import argparse
import oma_clt
from db.database import get_dbs
from apps.openstack.rsync.all_sync import allupdate
from apps.openstack.openstakapis import get_openstacksdk


def update_openstack():
    db = get_dbs()
    opensdk = get_openstacksdk(db=db)
    allupdate(db, opensdk)
    db.close()


# @click.command()
# @click.option('-name', type=str, default='wwwaxlz', help='input your name', prompt='your name:')
# def myfunc(name):
#     click.echo(name)
#
#
# myfunc()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog='cloud.py')
    subparsers = parser.add_subparsers(dest='command')
    # license
    license_parser = subparsers.add_parser('openstack', help='manage the openstack')
    license_parser.add_argument('--update', help='add license')

    args = parser.parse_args()
    # print(args.user_parser)
    if args.command == "license":
        print('ok')
    else:
        parser.print_help()
    if len(vars(args)) == 0:
        parser.print_help()
