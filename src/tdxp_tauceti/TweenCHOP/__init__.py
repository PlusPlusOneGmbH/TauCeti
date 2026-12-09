'''Info Header Start
Name : __init__
Author : Wieland PlusPlusOne@AMB-ZEPH15
Saveorigin : TauCeti_PresetSystem.toe
Saveversion : 2025.32460
Info Header End'''

from pathlib import Path

File = Path( Path(  __file__ ).parent, "TweenCHOP.tox" )

Default_Global_Op_Shortcut  = "TAUCETI_TWEENCHOP"


from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .extTweenChop import extTweenChop
    class Typing(extTweenChop):
        pass
else:
    class Typing:
        pass

__all__ = ["File", "Typing", "Default_Global_Op_Shortcut"]
