# -*- coding: UTF-8 -*-
import click
# import time
from openstack_datas import rsync

CONTEXT_SETTINGS = dict(help_option_names=['-h', '--help'])


@click.command(name='me')
def me():
    pass


@click.group()
@click.option('--debug/--no-debug', default=False)
@click.version_option()
def cli(debug):
    pass


# add command
cli.add_command(rsync)
cli.add_command(me)
if __name__ == '__main__':
    cli()
