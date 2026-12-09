'''Info Header Start
Name : __init__
Author : Wieland PlusPlusOne@AMB-ZEPH15
Saveorigin : TauCeti_PresetSystem.toe
Saveversion : 2023.12000
Info Header End'''

from pathlib import Path


# Tox, CustomOp 
Style = "Tox" 

# The __init__.py file needs to be located next to the toxfile.
File = Path( Path(  __file__ ).parent, "Tweener.tox" )

# If several components want to instanciate this ToxFile, but only one is required in the project,
# this member allows for a clearly defined global op shortcut.
# Using an UUID is not the worst approach, so there are now conflicts. 
# But usng something like PACKAGE_COMP name is also totaly apropiate.

Default_Global_Op_Shortcut = "TAUCETI_TWEENER"


from typing import TYPE_CHECKING
if TYPE_CHECKING:
  # This allows for importing Typing without having to import and instanciate the object an additional time.
  # Defining the typing as classes allows for te use of opex().asType which is a big improvement.
    from .extTweener import extTweener
    class Typing(extTweener):
        pass
else:
    class Typing:
        pass

# Make sure to only export required members.
__all__ = ["File", "Typing", "Default_Global_Op_Shortcut"]