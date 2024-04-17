import json
import os
from typing import Final, List

from dotenv import load_dotenv

load_dotenv()

vipsbin = os.getenv(r"VIPSLIB")
add_dll_dir = getattr(os, 'add_dll_directory', None)
if callable(add_dll_dir):
    add_dll_dir(vipsbin)
else:
    os.environ['PATH'] = os.pathsep.join((vipsbin, os.environ['PATH']))

TOKEN: Final[str] = os.getenv('TELEGRAM')
ADMINS: Final[List[int]] = json.loads(os.getenv('ADMINS'))
GROUP: Final[int] = int(os.getenv('GROUP'))

BLACKLIST = (
    "or[kc]",
    "hohol",
    "hurensohn",
    "arschloch",
    "fick(en|t)",
    "nazi",
    "ludwigshafen ",
    "rashist",
    "putler",
)
