# Introduction

Pykern provides a testing framework built on top of [pytest](http://docs.pytest.org) to eliminate much of the boilerplate in testing. This allows you to write simple tests.

The example below is a very basic demonstration of how to write a pykern test. The pkunit module is imported unqualified (which is the Radiasoft convention for modules imported and used only within one function)

`foo()` is invoked and compared against an expected value with `pkeq()` which compares expected values with actual (more on this later).

```python
def test_foo():
    from pykern import pkunit
    a = foo()
    e = expected_value
    pkunit.pkeq(e, a)
```
## Running Tests

You run the test with:

```bash
pykern test <path to test file>
```

If you want to run a specific test case then you can use 

```bash
pykern test <path to python test file> case=<pattern to match the case name>
```

You can also just invoke `pykern test` if there is a tests/ sub directory within the directory you invoke pykern in, or if you are in that tests/ directory

Even though `pykern test` is built on top of `pytest`, you'll want to get used to using `pykern test` rather than just `pytest ...`, because it sets up
the configuration environment properly, which you'll need for more
complex tests. Note also that if you are using Bivio's emacs macros,
you can run the test with `\C-c \C-m`.)

## PKunit module


The pykern.pkunit module is the bread and butter of the pykern testing framework. It contains various useful operations for unit tests.

### Basics

Some basic pkunit operations include

#### pkfail

```python
fmt_string = '{} failed'
pkunit.pkfail(fmt_string, 'this function')
```

Raises PKFail exception, with *args or **kwargs passed to fmt.format(*args, **kwargs) as message. PKFail is subclass of AssertionError

#### pkeq

```python 
pkeq(expect, actual)
```
Raises pkfail() if expect != actual

#### pkexcept

```python
with pkunit.pkexcept(<exception class>, <fmt_str>):
    <code that may trigger exception>
```
Expect an exception to be thrown and match or output msg

i.e. Code in the `with pkunit.pkexcept(...` block will not trigger exception of class `<exception class>`

Or, you can pass a regex into `pkexcept`

For example:

```python
with pkunit.pkexcept('missing parameter'):
    assert 0, 'missing parameter in call'
```
Expect output of exception to contain regex input

#### pkok
```python
pkunit.pkok(condition)
```

If `condition` is not true, throw PKFail with calling context

#### pkre
If actual does not match (re.search) expect_re, throw PKFail with calling context

This example from `sirepo/tests/uri_router_test.py` compares a uri value with a regex to make sure the uri is the correct format
```python
pkre('http://[^/]+/en$', uri)
```

### data_dir 
It's nice to have a directory full of files that will be useful for a particular test. `data_dir` computes the data directory based on the test name. The test data directory is always ``<test>_data``, where ``<test>`` is the name of the test's python module with the ``_test`` or ``test_`` removed.  For example, if the test file is ``setup_test.py`` then the directory will be ``setup_data``.

This example highlights the usefulness of not having to manage directory structure when writing tests:

```python
def test_example():
   f = data_dir('test_file.txt')
   text = pkio.read_text(f)
   actual = foo()
   pkeq(text, actual)
```

We just have to know what the name of the file in data_dir is and we can easily get the path to it

### work_dir
It's also useful to have a temporary directory for the output of operations of your test functions

`work_dir` returns ephemeral work directory, like `data_dir`, and creates it if necessary

### empty_work_dir

Removes `work_dir` if it exists and creates. All contents of the test directory will be removed. Returns empty work directory

The following example from `pykern/tests/pkio_test.py` makes use of an `empty_work_dir` to `write_text` to and to compare contents of writing.

Note that `res` in `res = pkio.write_text(str(expect_res), write_content)` is the path to the file written by` pkio.write_text`, and that `expect_res` is the path to the work directory.

```python
def test_write_text():
    """Also tests read_text"""
    from pykern import pkunit
    from pykern import pkio

    d = pkunit.empty_work_dir()
    expect_res = d.join('anything')
    expect_content = 'something\u2167'
    write_content = bytes(expect_content, 'utf-8')
    res = pkio.write_text(str(expect_res), write_content)
    assert expect_res == res, \
        'Verify result is file path as py.path.Local'
    with open(str(expect_res), 'rb') as f:
        assert write_content == f.read(), \
            'When write_text is called, it should write "something"'
    assert expect_content == pkio.read_text(str(expect_res)), \
        'When read_text, it should read "something"'
```
### save_chdir_work

Saves and chdir to new empty `work_dir`. Can be used in a `with` block:

```python
with pkunit.save_chdir_work():
    <do stuff in work dir>
```

`save_chdir_work` takes default parameter `is_pkunit_prefix` (set as False by default). This flag determines if the newly created `work_dir` will be the root of file I/O. 



### case_dirs

Sets up `work_dir` by iterating ``*.in`` in `data_dir` Every ``<case-name>.in`` is copied recursively to ``<case-name>`` in `work_dir`. This function then yields that directory. The test can then run the function to be tested. When test yields to the generator, this function looks for all files in `data_dir` in the sub-directory ``<case-name>.out``. Each of these expect files is compared to the corresponding `work_dir` actual file using `file_eq`.

Excel spreadsheets are supported. If you want to automatically compare xlsx files, you need to install ``pandas``, which will be used to convert Excel files as follows. If the name of the expect (out) file is ``foo.csv``, then the first sheet (sheet 0) in the corresponding work_dir xlsx will be converted to ``foo.csv`` before comparison.  If the expect (out) file has a ``#<digit>``, e.g. ``foo#3.csv``, then the fourth sheet will be extracted from the actual xlsx to ``foo#3.csv`` in the work_dir.

Returns:
    py.path.local: case directory created in work_dir (also PWD)

```python
for d in pkunit.caste_dirs():
    i = d.join(<fname>).read()
```
The above will read from the `work_dir` files that have been copied recursively from `data_dir` and save them in `i` to be used as needed.

### file_eq

file_eq is a flexible pkunit file comparison function.

The handle for file_eq is:
```python
def file_eq(expect_path, *args, **kwargs):
```

It takes an `expect_path` as well as keyword and positional arguments that set `actual` or `actual_path`.  If `expect_path` and `actual_path` both exist, they will be compared as plain text. If `actual_path` does not exist, it will be created from `actual`. 

`actual` will be set by args[0]. But if *args are not specified then `actual` will be determined by `actual_path` keyword argument, or by you setting `actual` as a keyword arg.

Note: you may only specify one or no positional args. This is because you can only provide one `actual`. Also, you may not provide both a positional `actual` and a keyword arg `actual`.

So you can provide `actual` as a positional arg, or as a keyword arg, or you can specify the `actual_path` as a keyword argument. This gives the user quite a bit of flexibility.

`expect_path` can take `.jinja`, `.json`, `.csv` or just plain text. `actual` can be all of the same as `expect_path` or even `.xlsx` which is   then converted to `.csv` to be compared with `expect_path`. Note that if you want to automatically compare xlsx files, you need to install `pandas`.

If `expect_path` ends in ``.json`` and `actual_path` does not exist, `pkjson` will be used to load `expect_path` and a data structure comparison will be used with `actual` and `actual_path` will be written. This allows easy testing of complex results.

If `expect_path` ends with ``.jinja``, it will be rendered with `pykern.pkjina.render_file`, and you must supply `j2_ctx` in kwargs.


#### file_eq Example:

Say you wanted to compare the result of some operations on an xlsx/csv file with an expected result.

```python
… operations that establish actual_path contents and set actual_path to variable `a` set to actual_path
file_eq(
    expect_path=’example.csv’,
    actual_path=a
)
```

#### Note: 

If you use file_eq and  get a diff that shows a `No newline at end of file` message for both `expect` and `actual` this can be ignored. However, there may be other diff between `expect` and `actual`, so carefully check the result of the test.




