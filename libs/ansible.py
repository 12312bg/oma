from ansible.parsing.dataloader import DataLoader
from ansible.inventory.manager import InventoryManager


def ansible_host(host, group, sources, active='add'):
    """"""
    loader = DataLoader()
    inventory = InventoryManager(loader=loader, sources=sources)
    groups = inventory.get_groups_dict()
    host_list = groups.get(group)
    with open(sources, 'r') as file:
        content = file.readlines()
    f = open('/data/apps/oma/install/kolla/multinode', 'w')
    for i in content:
        if i.strip() == '[compute]' or i.strip() == '[storage]':
            if host['ip'] not in host_list:
                f.write(f'{host["ip"]} ansible_port={host["ansible_ssh_port"]} ansible_ssh_pass={host["ansible_ssh_pass"]}' + '\n' )
    f.close()