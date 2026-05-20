#
# Copyright (C) 2026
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

class ComponentRequirement:
    def __init__(self, uid: str, equals: str | None = None, suggests: str | None = None) -> None:
        '''
        Represent a dependency for a component

        @param {str} uid The uid of the dependency
        @param {str | None} equals The exact version of the dependency
        @param {str | None} suggests A approximative version of the dependency (mainly used for natives, prefer `equals`)
        '''
        self.uid: str = uid
        self.equals: str | None = equals
        self.suggests: str | None = suggests


class InstanceComponent:
    def __init__(self, uid: str, version: str) -> None:
        '''
        Represent a component of a Minecraft instance

        @param {str} uid The uid of the component
        @param {str} version The version of the component
        '''
        self.uid: str = uid
        self.version: str = version
        self.cachedName: str | None = None
        self.cachedRequires: list[ComponentRequirement] = []
        self.cachedVersion: str | None = None
        self.important: bool | None = None
        self.dependencyOnly: bool | None = None # Mainly used for natives
        self.cachedVolatile: bool | None = None # Don't know the usage of this, but here anyway

