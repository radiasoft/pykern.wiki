### Naming

Naming in BOP is discussed some in [[ImportThoughts]].

#### Collision Avoidance

We have had many problems with, for example, CSS collisions with other frameworks.
Bootstrap uses `row` for a class name, which is far too general, for example, but
BOP did, too.

At the module level, we will be using similar names as core
Python, e.g. `import` needs to be `b_import` in PyBivio. Or you could
call it something completely different, but there's no guarantee it will
be unique forever. The same is true for `config`, which exists in PyPI and
therefore needs to be qualified in PyBivio. `b_config` would follow the
pattern.

If we go with the `b_import(mod_name)` model, then `mod_name` needs to
be globally unique even though it will resolve to `pybivio.mod_name` or
`my_app.mod_name`.

