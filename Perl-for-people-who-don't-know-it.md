We don't write much Perl at RadiasSoft but it still does crop up once in a
while. Usually in contexts for manipulating text (ex [fixing up
CMakeLists.txt](https://github.com/radiasoft/download/blob/eeb46bff27b549d7d9be16c7912b83b227635a07/installers/rpm-code/codes.sh#L25)). This
document is to help folks who don't know Perl learn enough
of it to read our code that uses Perl and hopefully write some of
their own.

## `$_`
[Documentation](https://squareperl.com/en/perl-default-variable)<br/>
`$_` is the default variable. There are commands that use the default variable when no args are supplied (ex print)

## `perl -pi -e`
[Documentation](https://www.perl.com/pub/2004/08/09/commandline.html)<br/>
- `-e` execute the following command
- `-p` means for every line of the file print the contents of $_
- `-i` "inplace" means write the output of the command to the input file

```bash
# prints the line number and line for each line in file.txt
perl -p -e '$_ = "$.: $_"' file.txt
```

## `.=`
[Documentation](https://stackoverflow.com/a/14444320/5518313)<br/>
`.` is string concatentation
```bash
# concat bar with foo and print
perl -e '$_ = "foo"; $_ .= "bar"; print'
```

## `q`
[Documentation](https://www.perl.com/article/7/2013/3/30/Quoting-strings-in-Perl---even-ones-containing-apostrophes-and-quote-or-speech-marks/)<br/>
`q` is the quote operator. It allows you to quote a string that
contains quotes.
```perl
# Preserves quotes
perl -e 'print q{"hello world"}'
# Quotes are lost
perl -e 'print "hello world"'
```

## Text substitution
```bash
# Replace foo with bar in file.txt
perl -pi -e 's/foo/bar/' file.txt
```

## Understanding
[`codes_cmake_fix_lib_dir`](https://github.com/radiasoft/download/blob/eeb46bff27b549d7d9be16c7912b83b227635a07/installers/rpm-code/codes.sh#L25)<br/>

```bash
codes_cmake_fix_lib_dir() {
    # otherwise uses ~/.local/lib64
    perl -pi -e '/include\(GNUInstallDirs/ && ($_ .= q{
set(CMAKE_INSTALL_LIBDIR "lib" CACHE PATH "Library installation directory." FORCE)
GNUInstallDirs_get_absolute_install_dir(CMAKE_INSTALL_FULL_LIBDIR CMAKE_INSTALL_LIBDIR)
})' CMakeLists.txt
}
```

In Python this is:

```py
import sys

for p in sys.argv[1:]:
    d = ''
    with open(p) as f:
        for l in p.readlines():
            if 'include(GNUInstallDirs' in l:
                l += '''
set(CMAKE_INSTALL_LIBDIR "lib" CACHE PATH "Library installation directory." FORCE)
GNUInstallDirs_get_absolute_install_dir(CMAKE_INSTALL_FULL_LIBDIR CMAKE_INSTALL_LIBDIR)
'''
            d += l
    with open(p, 'w') as f:
        f.write(d)
```

