# Setting up projects

ProjEx is a tool that sets up a Python project. You invoke it in a fresh
GitHub clone as follows:

```bash
git clone https://github.com/radiasoft/rs_synergia
cd rs_synergia
pykern projex init_rs_tree 'Support tools for Synergia'
pykern setup.py develop
```

This will give you all you need to run the project and upload it to PyPI.

### Configuring PyPI

When you setup PyPI, you should start with the
[test site](https://testpypi.python.org). The packages should be registered
with the `builder` user. First click on `Package submission` on the left side:

![Package Submission Link](i/pypi-package-submission.png]




https://testpypi.python.org/pypi?%3Aaction=submit_form
[pykern.pksetup.pkdeploy](http://pykern.readthedocs.org/en/latest/pykern.html#pykern.pksetup.PKDeploy)
provides full automation for
[PyPI](https://pypi.python.org/pypi), [Travis](http://travis-ci.org), and [ReadTheDocs](http://readthedocs.og).
You start by using
[pykern.pkcli.projex](http://pykern.readthedocs.org/en/latest/pykern.html#pykern.pkcli.projex)
as follows:

All the pieces are in place at this point.

### Configuring GitHub

Make sure you add `builder-radiasoft` as an admin of the GitHub repo:



#### Travis

make sure escape PKSETUP_PYPI_PASSWORD 'foo'

###

The first step towards
Since rs_synergia was setup with pykern projex, it's fairly easy.

First step is to register on testpypi.python.org. We may want to have a shared login, e.g. radiasoft, since you can't register organizations. I can set that up if you want. We'll do the same for pypi.python.org, but we should start with test.

Next register with travis-ci.org. I think you'll automatically be given access to our repos. There's a page where you can turn on a repo build. You'll need to update the settings for the project to have three variables:

PKSETUP_PYPI_IS_TEST=1
PKSETUP_PYPI_PASSWORD=secret
PKSETUP_PYPI_USER=secret

There doesn't seem to be a way to add these globally, just per project.

I'd also recommend adding readthedocs.org so we have online documentation like pykern.readthedocs.org. There's configuration here you need to set. We use Napoleon Sphinx for documentation, which parses the Google Python Coding Style. Read Marching toward Legible Docstrings for more details.

Perhaps it would be interesting to create a screencast of this process and/or create a wiki page with screenshots. It's unfortunately a very manual process.

https://github.com/radiasoft/pykern/wiki/PythonDoc
