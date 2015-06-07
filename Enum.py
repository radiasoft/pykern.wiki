class xEnum(object):
    """Enumerated type intialization"""

    __class_initialized = False
    __list = []
    __dict = {}

    def __new__(cls, initializer=None):
        if not cls.__class_initialized:
            return object.__new__(cls)
        if type(initializer) == str:
            initializer = initializer.upper()
            assert initializer in cls.__dict, \
                '{}: name not found in {}'.format(initializer, cls)
            return cls.__dict[initializer]
        if type(initializer) == int:
            assert initializer in cls.__list, \
                '{}: index not found in {}'.format(initializer, cls)
            return cls.__list[initializer]
        if type(initializer) == cls:
            return initializer
        raise AssertionError('{}: unknown initializer for {}'.format(initializer, cls))

    def __init__(self, fields):
        if hasattr(self, '_initialized'):
            print(dir(self))
            return
        self._initialized = False
        for k, v in fields.items():
            setattr(self, k, v)
        self._initialized = True

    def __setattr__(self, name, value):
        if hasattr(self, '_initialized'):
            assert not self._initialized, \
                '{}: enumerated values may not be changed'.format(name)
        super(xEnum, self).__setattr__(name, value)

    def __cmp__(self, other):
        return self.index.__cmp__(other)

    @classmethod
    def declaration(cls, *args):
        """Declare class variables as enumerated type."""
        cls.__list = [None] * len(args)
        for index, decl in enumerate(args):
            d = decl if hasattr(decl, '__iter__') else [decl]
            if len(d) < 3:
                d.extend((None, None))
            assert d[0], \
                'zero length string for label at index={}'.format(index)
            a = {}
            a['label'] = d[0]
            a['description'] = a['label'] if d[1] is None else d[1]
            a['name'] = xEnum._py_ident(a['label']) if d[2] is None else d[2]
            a['index'] = index
            assert not hasattr(cls, a['name']), \
                '{}: duplicate enumerated type or invalid ident'.format(a['name'])
            e = cls(a)
            setattr(cls, a['name'], e)
            cls.__list[a['index']] = e
            cls.__dict[a['name']] = e
        cls.__class_initialized = True


    @staticmethod
    def _py_ident(label):
        """Convert to a python identifier"""
        res = label.upper()
        res = res.replace('&', ' and ')
        res = re.sub(r'\W+', '_', res)
        res = re.sub(r'_{2,}', '_', res)
        res = re.sub(r'^_|_$', '', res)
        assert len(res) > 0, \
            '{}: unable to compute python identifier from label'.format(label)
        return res
