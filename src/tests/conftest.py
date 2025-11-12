#Test for smooth imports

import sys, os

# Ensure /content is on sys.path for imports in Colab
ROOT = "/content"
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
