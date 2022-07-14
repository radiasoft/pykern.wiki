### Module Imports

Discussion about how modules should be imported in PyBivio apps.

#### History

[Bivio::IO::ClassLoader](https://github.com/biviosoftware/perl-Bivio/blob/master/IO/ClassLoader.pm)
introduced a novel concept called "class maps". When a class is loaded through
[ClassLoader->map_require](https://github.com/biviosoftware/perl-Bivio/blob/master/IO/ClassLoader.pm#L180),
it's fully-qualified class name is found along a path of qualified prefixes.
For example, to load the `CalendarEvent` model in
[Cal54](https://github.com/biviosoftware/perl-Cal54), you would say:

```perl
Bivio::IO::ClassLoader->map_require('Model', 'CalendarEvent');
```

This would load the class `Cal54::Model::CalendarEvent`, which
subclasses `Bivio::Biz::Model::CalendarEvent`.  Cal54 is a temporal
search engine so `CalendarEvent` is an important class. However, in
[PetShop](https://github.com/biviosoftware/perl-Bivio/tree/master/PetShop),
the same call would load `Bivio::Biz::Model::CalendarEvent`, because
PetShop hasn't subclassed `CalendarEvent`.

ClassLoader implements mapped clases on top of the language import mechanism. It
maintains a list of class maps of the form:

```perl
    'maps' => {
      'TestLanguage' => [
        'Bivio::PetShop::Test',
        'Bivio::Test::Language'
      ],
      'View' => [
        'Bivio::PetShop::View',
        'Bivio::UI::View'
      ],
      'Model' => [
        'Bivio::PetShop::Model',
        'Bivio::Biz::Model'
        ],
```

For a given class map, it prefixes the simple class name with each
fully-qualified package prefix until it finds the class.

Mapped classes is a software pattern is called
[Dependency Injection](http://en.wikipedia.org/wiki/Dependency_injection),
which is a specific instance of
[Inversion of Control](http://en.wikipedia.org/wiki/Inversion_of_control).
It has become more popular as people build larger systems, and particularly,
as they write more tests.
Dependency Injection is hard to do without support from the framework.
[Mock Objects](http://en.wikipedia.org/wiki/Mock_object) is a coarse tool,
because it can't selectively modify a module dependency whereas
`Bivio::IO::ClassLoader` can.

[Some people do not consider](http://stackoverflow.com/questions/1425086/are-there-any-inversion-of-control-frameworks-for-javascript)
[Service Location](http://en.wikipedia.org/wiki/Service_locator_pattern)
as dependency injection. I think their view is too rigid.
In Python or Javascript, modules are actually
instances and there is powerful introspection which allows implicit
configuration of those instances driven off the importing
package. This inversion of control allows the importer to configure
the instance it returns. If the importer can choose whatever instance
it wants, even one that is mocked.

#### Python's Import Mechanism

Python's import mechanism is extremely complex. You can write an
[importer](https://docs.python.org/3/glossary.html#term-importer) which
has complete control.

While we could write an `importer`, this would completely redefine the
meaning of the `import` statement. This is definitely not Pythonic as
most people would consider it
[Monkey Patching](http://en.wikipedia.org/wiki/Monkey_patch), which
is subobptimal.

The other problem is that we actually want to be able to refer to both
instances of the class (in Perl).  In the example of Cal54 above, we
need all the original logic in `Bivio::Biz::Model::CalendarEvent` to be
accessible and callable by `Cal54::Model::CalendarEvent`. Therfore,
both classes need to be imported, and Python doesn't have a mechanism
for talking about two modules in this way.

#### Improving `Bivio::IO::ClassLoader`

When `Bivio::IO::ClassLoader` was written, we didn't have experience
with mapped classes. The mapping mechanism was built too general. You
can have any number of prefixes in a map, which is only really used
for loading UI widgets.  The other case is when there were multiple
`ShellUtil` (command line script) directories, but this was caused by
a lack of consistency in the naming.

An better approach is to require the mapping to be a list of root packages
for all classes. For example, the root path for the PetShop application
would be `['Bivio', 'Bivio::PetShop']`. If you wanted to load a model,
you'd ask for `Model::CalendarEvent`, and the importer would search the
two roots, left to right until it found one.

#### `b_import`

The proposed solution is therefore to have a simple module which allows
a list of roots to be configured dynamically.

To import, a module would simply:

```python
from pybivio import b_import

_FOO = b_import("model.foo")
```

Since this will be a heavily used feature, we will break the re-export rule
and export the implementation from `pybivio.module_importer` (or whatever
the name ends up being).

Note that this has exactly the same semantics as `import` in that _FOO is
just an alias for the entry in [`sys.modules`](https://docs.python.org/3.4/library/sys.html#sys.modules).
`b_import` would be responsible for calling
[`importlib`](https://docs.python.org/3/library/importlib.html) to
search the root path for the module.

All modules could be loaded this way, even standard modules, so `b_import`
needs an implicit empty prefix to search last. This means that naming
a module should avoid conflicts with standard libraries.

To this, I propose that all mapped modules begin with `b_`, e.g.
`b_model.calendar_event` instead of `model.calendar_event`. While
[PEP8](https://www.python.org/dev/peps/pep-0008/) frowns on underscores
in module names, many packages use them, and I see no reason to not to
in this case.

A module cannot import itself so `b_import` will detect the calling module's
fully-qualified module name, and start searching in the root package path
from the point at which the calling module is found.

#### Bootstrapping

The root package path needs to be configured at program startup. It has to be something like:

```python
from pybivio.b_importer import set_import_path

set_import_path(["cal54", "pybivio"])
```

The question is which module is reponsible to do this. In BOP, there are very few entry
points to execute code: [`bivio`](https://github.com/biviosoftware/perl-Bivio/blob/master/Util/bivio)
and [`Bivio::Agent::HTTP::Dispatcher`](https://github.com/biviosoftware/perl-Bivio/blob/master/Agent/HTTP/Dispatcher.pm).

The particular problem we have right now is the command line execution
environment. The `bivio` solution is useful, but not good enough. The
proposal is that each application have its own `commander` script. `pybivio`
would invoke commands only in the framework, e.g.

```bash
pybivio user look_up fred@example.com
```

In PetShop, this would be:

```bash
petshop user look_up fred@example.com
```

The implementation of `pybivio` might be:

```python
from pybivio import b_import

b_import("b_commander").main()
```

And, `petshop` might be:

```python
from petshop import b_import

b_import("b_commander").main()
```

The `petshop` module would import `pybivio` and then
call a function to insert its root package into the root package path
before delegating `b_import` to `pybivio.b_import`.

#### Unsolved problems

* Modules do not have an inheritance mechanism. For the time being, this
feature would only be practically useful for object-oriented modules, which
is the first case that's needed (command line utilities).
