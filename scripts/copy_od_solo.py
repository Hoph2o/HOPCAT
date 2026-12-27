from __future__ import absolute_import
from reaper_python import *
import C3toolbox

CAT_LABEL = "Copy OD/Solo to Pro Keys"
CAT_CATEGORY = "Pro"
CAT_ORDER = 1

APP_DESCRIPTION = "Copy the solo/overdrive from Keys to Pro Keys"

form = None

def launch():
    C3toolbox.startup()
    C3toolbox.copy_od_solo()

if __name__ == '__main__':
    launch()
    #C3toolbox.startup()
    #C3toolbox.copy_od_solo()

