### Configuration

Discussion about how configuration should work in PyBivio.

#### History

[Configuration in BOP](https://github.com/biviosoftware/perl-Bivio/wiki/IO.Config)
frames my ([@robnagler](https://github.com/robnagler)) thinking. It would be silly
to deny it so I'm going to talk about it first.

Here are the features I like:

* Decentralized: Classes register the configuration they require including default values.
* Defined Merging: The order and semantics of multiple independent configuration files are well defined, including command line and in-program (for testing, usually) overrides.
* Deployment Context: Applications and BOP define values for development, test, and production.
* Nested Overrides: Application default config (e.g. [Bivio::PetShop::BConf](https://github.com/biviosoftware/perl-Bivio/blob/master/PetShop/BConf.pm)) inherit from [Bivio::BConf](https://github.com/biviosoftware/perl-Bivio/blob/master/BConf.pm).
* Pure Perl: The syntax and semantics are Perl, which allows natural expression and flexibility.
* Simplicity: A single (361 NCLOC) class implements all the semantics including command line parsing

Here are missing features or things I don't like:

* Alternative Parsers: RadiaSoft needs to extra configuration metadata from a spreadsheet
* Assertions: Cross-value checking assertions should be explicit in metadata
* Centralization: Declarations should be self-documenting and output in a central list
* Dependent Values: Values should be computable from other values through dependency computations
* Dry Run: Configuration checks should be callable without running the program
* Environment Variables: All values should be overridable with environment variables. BOP uses command-line switches, which are difficult to pass server execution environments.
* Global Access: Any module should be able to retrieve any other module's config (subclasses in particular need this).
* Metadata: Named config should be defined
* Namespaces: Values should be accessible easily, e.g. cfg.foo.bar vs cfg['foo']['bar']
* Object-Oriented: Values should be objects in an object hierarchy for easier overrides and abstractions
* Read-Only Access: Modules should not be able to modify the config
* Search Path: Files should be accessed by a search path instead of a single directory
* Types: Values should be typed and parsed centrally, much like [Forms in BOP](https://github.com/biviosoftware/perl-Bivio/blob/master/Biz/FormModel.pm)

#### Existing Modules

Python and various frameworks has many configuration modules. They
mostly focus on the syntax of the configuration files and miss some of
the key points above.  Configuration file syntax can be Python at
first so that `eval` is the basic parser, but
[YAML](http://pyyaml.org/wiki/PyYAML) or
[JSON](https://docs.python.org/3.3/library/json.html) could also be
used just as easily.

The other major problem missing is that configuration needs to
be driven by the framework, not the application. None of
the modules define the policy for how files are found or
merged. These policies will change over time.

We also want a simple method for defining configuration so we
can generate the module from a spreadsheet.

#### b_config.py

The proposed solution would look something like this:

```python
class Main(object):

    @classmethod
    def b_config_handler(cls, cfg):
        cfg('param1', int, 'something configured with an int')
        cfg('param2', float, 'something else configured')

    def b_importer_handler(cls):

```

every class gets a cfg variable so only class level configuration. cfg is
not accessible as self (need to look at clearing out (override in super class)?)

config order is defined so you can always register config based on your
dependents.



