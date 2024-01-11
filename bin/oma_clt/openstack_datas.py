import envs
import click
import timeit
from db.database import get_dbs
from apps.openstack.rsync.all_sync import allupdate
from apps.openstack.openstakapis import get_openstacksdk


@click.group()
def rsync():
    return ''


@click.command()
@click.option('--count', default=1, help='Number of greetings.')
def version(count):
    """Display the current version."""
    click.echo('version=1.0')


@click.command(name='update')
# @click.option('--version', '-v', default=True)
def update_openstack():
    db = get_dbs()
    opensdk = get_openstacksdk(db=db)
    allupdate(db, opensdk)
    db.close()


rsync.add_command(update_openstack)
rsync.add_command(version)
