#  Copyright (C) 2016 The Gvsbuild Authors
#
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, see <http://www.gnu.org/licenses/>.

from gvsbuild.utils.base_builders import Meson
from gvsbuild.utils.base_expanders import Tarball
from gvsbuild.utils.base_project import Project, project_add


@project_add
class Libffi(Tarball, Meson):
    def __init__(self):
        Project.__init__(
            self,
            "libffi",
            version="3.8.3",
            repository="https://github.com/libffi/libffi",
            archive_url="https://github.com/libffi/libffi/releases/download/v{version}/libffi-{version}.tar.gz",
            hash="ec4eced49619165c5a18a66b00a0a501250e74eb1b0e7b6547c8beabf95a98e2",
            dependencies=["ninja", "meson"],
        )

    def build(self):
        Meson.build(self, meson_params=["-Dtests=false"])
        self.install(r"LICENSE share\doc\libffi")
