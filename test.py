import sys
from baidutransfer.__main__ import test

sys.argv = [
    "url", "$share_url",
    "-p", "$password"
]

test()