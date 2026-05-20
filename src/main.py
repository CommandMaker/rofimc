from .multimc.multimc import MultiMC

multimc = MultiMC(multimc_exec_path='/usr/bin/multimc', multimc_data_path='/home/command_maker/.local/share/multimc')

instances = multimc.list_instances()

for instance in instances:
    print(f'Composants de l\'instance {instance.name}')

    for component in instance.components:
        print(component.cachedName)
