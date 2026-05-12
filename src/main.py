from .multimc.multimc import MultiMC

multimc = MultiMC(multimc_exec_path='/usr/bin/multimc', multimc_data_path='/home/command_maker/.local/share/multimc')
_ = multimc.run_instance('1.21.11')
