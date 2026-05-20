#
# Copyright (C) 2026  CommandMaker
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

#======================================================================
# MultiMC module : This module is used to execute MultiMC commands,
# such as launching an instance. This is a wrapper around the
# command line interface of MultiMC. If you want to manage instances,
# you are looking for the "instance" submodule
#======================================================================

import os
from subprocess import run
from os import X_OK, access, path

from src.multimc.instance.instance import MinecraftInstance

class MultiMC:

    def __init__(self, multimc_exec_path: str, multimc_data_path: str) -> None:
        '''
        Build a new MultiMC wrapper instance

        @param {str} multimc_exec_path The path of the MultiMC executable
        @param {str} multimc_data_path The path where MultiMC stores its data (instances, assets, ...)
        '''
        self.exec_path: str = multimc_exec_path
        self.data_path: str = multimc_data_path

        _ = self.check_health() # Perform a checkhealth when creating instance


    def check_health(self) -> bool:
        '''
        Check if MultiMC installation is valid
        '''
        if not path.exists(self.exec_path) or not path.isfile(self.exec_path) or not access(self.exec_path, X_OK):
            raise Exception('The provided MultiMC executable path is invalid or not executable')

        if not path.exists(self.data_path) or not path.isdir(self.data_path):
            raise Exception('The provided MultiMC data path if invalid or is not a directory')

        return True


    def get_version(self) -> str:
        '''
        Get MultiMC version

        @returns {str} The MultiMC version
        '''
        output = self.__run_shell(['--version'])[0].split('\n')

        for line in output:
            if line.startswith('Version'):
                return line.split(' ', maxsplit=1)[1]

        return '' # Should not happen but for the LSP

    def run_instance(self, instance_name: str) -> int:
        '''
        Run the specified instance

        @param {str} instance_name: The name of the folder of the instance
        @returns {int} The return code of the process
        '''
        _, status = self.__run_shell(['--launch', instance_name])
        return status


    def list_instances(self) -> list[MinecraftInstance]:
        '''
        Return the list of instances as classes

        @return {list[MinecraftInstance]} The list of instance as usable objects
        '''
        instanceFolder = path.join(self.data_path, 'instances')

        if not path.exists(instanceFolder) or not path.isdir(instanceFolder):
            raise Exception('The instances folder does not exists or is not a folder')

        folder_list = os.listdir(instanceFolder)
        instances: list[MinecraftInstance] = []

        for instance in folder_list:
            if instance != '_LAUNCHER_TEMP' and path.isdir(path.join(instanceFolder, instance)):
                instances += [MinecraftInstance(path.join(instanceFolder, instance))]

        return instances


    def __run_shell(self, args: list[str], input: str | None = None) -> tuple[str, int]:
        '''
        Run a MultiMC command

        @param {list[str] | None} args The args to run the command with
        @param {str | None} input The stdin data to input before run
        @returns {tuple[str, int]} Returns the stdout and output code of the process
        '''

        res = run([self.exec_path] + args, input=input, text=True, capture_output=True, universal_newlines=True)
        if res.returncode != 0:
            raise Exception(f'The MultiMC command failed with error : "{res.stderr}"')

        return res.stdout, res.returncode
