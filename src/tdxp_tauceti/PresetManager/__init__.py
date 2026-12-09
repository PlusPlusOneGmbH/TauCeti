'''Info Header Start
Name : __init__
Author : Wieland PlusPlusOne@AMB-ZEPH15
Saveorigin : TauCeti_PresetSystem.toe
Saveversion : 2025.32460
Info Header End'''

from pathlib import Path

File = Path( Path(  __file__ ).parent, "PresetManager.tox" )
Default_Global_Op_Shortcut = "TAUCETI_PRESETMANAGER"


from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .extParStack import extParStack
    from .extTauCetiManager import extTauCetiManager
    class Typing( extParStack, extTauCetiManager):
        pass
else:
    class Typing:
        pass

__all__ = ["File", "Typing", "Default_Global_Op_Shortcut"]
