"""Compatibility imports for the former wechat_sdk package name."""

import sys
from importlib import import_module
from importlib.abc import Loader, MetaPathFinder
from importlib.util import find_spec, spec_from_loader

import wechat_sdk_python


class _LegacyImports(MetaPathFinder, Loader):
    """Resolve legacy submodules lazily so both names share the same classes."""

    def find_spec(self, fullname, path=None, target=None):
        """为旧包名查找对应的模块规格.

        Args:
            fullname: 模块的完整导入名。
            path: 父包的模块搜索路径。
            target: 重新加载时的目标模块。

        Returns:
            旧模块名对应的 ModuleSpec，未匹配时为 None。
        """
        if fullname.startswith("wechat_sdk."):
            spec = find_spec(fullname.replace("wechat_sdk.", "wechat_sdk_python.", 1))
            if spec is not None:
                is_package = spec.submodule_search_locations is not None
                alias = spec_from_loader(fullname, self, is_package=is_package)
                alias.loader_state = spec.name
                return alias
        return None

    def exec_module(self, module):
        """将旧模块名指向已加载的 SDK 模块.

        Args:
            module: 正在加载的兼容模块。
        """
        sys.modules[module.__name__] = import_module(module.__spec__.loader_state)


sys.meta_path.insert(0, _LegacyImports())
sys.modules[__name__] = wechat_sdk_python
