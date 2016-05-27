We use [Google Python Coding Style](http://sphinxcontrib-napoleon.readthedocs.io/en/latest/example_google.html)
for our Python.

Install sphinx:

```bash
pip install sphinx sphinxcontrib-napoleon
mkdir docs
sphinx-quickstart
# docs is subdirectory, use source & build
```

* Add `'sphinxcontrib.napoleon'` to `extensions = []` to `source/conf.py`
* Add these lines to `source/conf.py`:
```python
napoleon_include_special_with_doc = True
napoleon_include_private_with_doc = True
```
* Add `modules` (output of napoleon) to `source/index.rst` after `toctree`:

```rst
.. toctree::
   :maxdepth: 2
   modules
```

This part should be in a bash script which is called by `travis.yml`. Whole thing
probably should be automated in a project setup (TODO(nagler): look around for this)

```bash
sphinx-apidoc -f -o docs/source radtrack
cd docs
make html
```

Some rules:

* `__init__` methods should not be documented. Use class level docstring. Napoleon is
hardwired to not include `__init__`.
* Use docstrings for attributes in __init__ like this:
```python
self.param1 = arg1
"""some description of param1"""
```
* Use `#:` for class and module attribute doc:
```python
#: some docstring for the attr
the_attr = 33
```



