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

import os
import json

from src.multimc.instance.instance_component import ComponentRequirement, InstanceComponent

type json_value_t = str|bool|int|json_t|list[json_value_t]
type json_t = dict[str, json_value_t]


class MinecraftInstance:
    def __init__(self, path: str) -> None:
        '''
        Represent a MultiMC Minecraft instance

        @param {str} path The name of the folder of the instance
        '''
        self.path: str = path
        self.options: dict[str, str] = {}
        self.components: list[InstanceComponent] = []
        self.name: str = ''

        self.load_instance_cfg()
        self.load_instance_components()


    def load_instance_cfg(self) -> None:
        '''
        Load the instance.cfg file in a dictionnary for easier use
        '''
        cfgPath = os.path.join(self.path, 'instance.cfg')

        if not os.path.exists(cfgPath):
            raise Exception(f'Cannot find instance.cfg for instance {self.path}')

        with open(cfgPath, 'r') as f:
            for line in f:
                split = line.split('=', 1)
                self.options[split[0]] = split[1].rstrip()

        self.name = self.options['name']


    def load_instance_components(self) -> None:
        '''
        Load the mmc-pack.json in a dictionnary for easier use
        '''
        mmcPath = os.path.join(self.path, 'mmc-pack.json')

        if not os.path.exists(mmcPath):
            raise Exception(f'Cannot find mmc-pack.json for instance {self.path}')

        with open(mmcPath, 'r') as f:
            root: json_t = json.load(f) # pyright: ignore[reportAny]
            if type(root) != dict:
                raise Exception(f'The content of mmc-pack.json for instance {self.name} is invalid')

            if 'components' in root and type(root['components']) == list:
                for component in root['components']:
                    if type(component) != dict:
                        continue

                    uid: str = str(component['uid'])
                    version: str = str(component['version'])
                    componentInstance = InstanceComponent(uid, version)
                    componentInstance.cachedName = str(component['cachedName']) if 'cachedName' in component else None
                    componentInstance.cachedVersion = str(component['cachedVersion']) if 'cachedVersion' in component else None
                    componentInstance.important = bool(component['important']) if 'important' in component else None
                    componentInstance.cachedVolatile = bool(component['cachedVolatile']) if 'cachedVolatile' in component else None
                    componentInstance.dependencyOnly = bool(component['dependencyOnly']) if 'dependencyOnly' in component else None

                    if 'cachedRequires' in component and type(component['cachedRequires']) == list:
                        requires = component['cachedRequires']

                        for require in requires:
                            if type(require) != dict:
                                continue

                            uid = str(require['uid'])
                            requirement = ComponentRequirement(uid)
                            requirement.equals = str(require['equals']) if 'equals' in require else None
                            requirement.suggests = str(require['suggests']) if 'suggests' in require else None

                            componentInstance.cachedRequires += [requirement]

                    self.components += [componentInstance]

