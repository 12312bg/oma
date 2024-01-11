import click
import time

print(time.time())


@click.command()
def version():
    click.secho('version 1.0', fg='green')


@click.command()
def test():
    all_the_users_to_process = ['a', 'b', 'c']

    def modify_the_user():
        time.sleep(0.5)

    with click.progressbar(all_the_users_to_process) as bar:
        for user in enumerate(all_the_users_to_process):
            modify_the_user()
            bar.update(1)
