### Mockup Module


```python
# -*- coding: utf-8 -*-
""" A sample command-line interpreter program. It is called with:

        pybivio <module> <func> <args...>

    This searches for b_task.<module> and executes <func>, which must be
    decorated with @b_task.api. Anything can be executed from the command
    line, wsgi, etc.

    :copyright: Copyright (c) 2015 Bivio Software, Inc.  All Rights Reserved.
    :license: MIT, see LICENSE for more details.
"""

from pybivio import b_import

re = b_import("re")
b_task = b_import("b_task")
datetime = b_import("datetime")


class MC(b_task):
    """All code in PyBivio module is contained in a class called 'M', which
    is treated like a module, that is, if b_import finds a class 'M' in a
    module which is imported, it will return the class instead of the module.
    This enables module-level inheritance which is important to allow overrides
    of modules by the app."""

    @staticmethod
    def b_config_decls(mc, decl):
        """Configuration metadata are made with decl(). See
        b_config.decl for parameters.
        """
        decl(
            "tag",
            str,
            None,
            "tag for each line echoed",
            checker=mc._check_tag,
            is_required=True,
        )
        decl("to_upper", bool, False, "make the line upper case")
        decl(
            "format",
            str,
            None,
            "format string. Special values: {datetime}, {result}, {tag}",
            checker=mc._check_format,
        )

    @staticmethod
    def b_config_checker(mc, cfg):
        """Cross configuration validator. You can refer to other module's
        config if you want, because it has already been initialized."""
        if cfg.format is None and cfg.tag is not None:
            cfg.format = "{tag}: {result}"

        if cfg.format is not None and cfg.tag is None:
            if "{tag}" in cfg.format:
                return

    @b_task.b_api
    def module_attr(self, module_object_name):
        """Output Python object specified as a fully-qualified name as a string"""
        self.print_progress("starting formatting...", eol=False)
        m = re.search(r"^([^\.]+)\.([^\.]+)$", module_object_name)
        if not m:
            self.usage_error(
                module_object_name, "module_object_name must be fully qualified object"
            )
        mod_name = m.group(1)
        obj_name = m.group(2)
        try:
            mod = b_import(mod_name)
        except ImportError:
            self.usage_error(mod_name, "module could not be imported")
        try:
            obj = getattr(module, obj_name)
        except ImportError:
            self.usage_error(obj_name, "object not found in {}".format(mod_name))
        self.print_progress("done", eol=False)
        return self._format(str(obj))

    def _format(self, result):
        """Format result according to configuration"""
        if self.format:
            result = self.format(
                tag=self.tag, result=result, datetime=str(datetime.now)
            )
        if self.to_upper:
            result = result.upper()
        return result

    @staticmethod
    def _check_format(format):
        """Verify format is syntactically correct"""
        format.format(tag="", datetime="", result="")

    @staticmethod
    def _check_tag(tag):
        """Verify tag is no longer than 23 chars"""
        assert len(tag) <= 23, "too long (> 23 chars)"
```
