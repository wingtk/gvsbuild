#  Copyright (C) 2026 The Gvsbuild Authors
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
import sys
from pathlib import Path

from gvsbuild.utils.base_expanders import Tarball
from gvsbuild.utils.base_project import Project, project_add


class PyGObjectStubsBase(Tarball, Project):
    """Typing stubs for PyGObject.

    Gtk 3 and 4 are both imported as Gtk, so a wheel can only have the stubs for
    one of them. The build tag gives each wheel its own file name.
    """

    def __init__(self, name, stub_config, build_tag):
        Project.__init__(
            self,
            name,
            version="2.20.0",
            repository="https://github.com/pygobject/pygobject-stubs",
            archive_url="https://files.pythonhosted.org/packages/source/p/pygobject_stubs/pygobject_stubs-{version}.tar.gz",
            hash="fd61ebf27a893e3b162e0dfb84d80de92ef33f8fdf144298e178239934bce8df",
            dependencies=["pygobject"],
        )
        self.stub_config = stub_config
        self.build_tag = build_tag

    def build(self):
        python_exe = str(Path(sys.executable).parent / "python.exe")
        # The wheel is the only output, so build it even without --py-wheel
        self.exec_vs(
            [
                python_exe,
                "-m",
                "build",
                "--wheel",
                f"--config-setting=config={self.stub_config}",
                f"--config-setting=--build-option=--build-number={self.build_tag}",
            ]
        )
        self.install_dir("dist", "python")
        self.install(rf".\LICENSE share\doc\{self.name}")


@project_add
class PyGObjectStubs(PyGObjectStubsBase):
    def __init__(self):
        PyGObjectStubsBase.__init__(
            self,
            "pygobject-stubs",
            stub_config="Gtk4,Gdk4,GdkWin324,GtkSource5",
            build_tag="1gtk4",
        )


@project_add
class PyGObjectStubsGtk3(PyGObjectStubsBase):
    def __init__(self):
        PyGObjectStubsBase.__init__(
            self,
            "pygobject-stubs-gtk3",
            stub_config="Gtk3,Gdk3,GdkWin323,GtkSource4",
            build_tag="1gtk3",
        )
