PyKern automates the creation of a Python module or library that will be ready for use with PyPI, Read The Docs and related services. 

Here are simplified instructions, which only work for RadiaSoft projects:

First, create a RadiaSoft GitHub repository with no files. I've ​used 'rsfriction' as an example. Assuming you are in a RadiaSoft VM (or in any unix-like environment where pykern is properly installed), do the following (or equivalent, using the name of your repository and an appropriate text string):

    cd
    cd src/radiasoft/
    git clone https://github.com/radiasoft/rsfriction.git
    cd rsfriction
    pykern projex init_rs_tree "Python library for simulating the dynamical friction force exerted on ions by magnetized electrons"
    git commit -am "initial setup"
    git push

One can also work with a non-RadiaSoft repository, but the argument "init_rs_tree" must be changed to "init_tree" and then several string arguments must be supplied.

Helpful hints can be obtained from

    pykern projex -h

however, I recommend looking at the source code here:
https://github.com/radiasoft/pykern/blob/master/pykern/pkcli/projex.py
