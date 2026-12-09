# Makre sure subpackages are imported so they can be accesses via the mod. method.
from . import PresetManager, Tweener, PresetDashboard, PresetCuelist, PresetChopMapper, TweenCHOP


# Which version of the tdp spec this one follows.
TDXP_SPEC_VERSION = 2

# Futureproofing
Minimum_TD_Version = "2025.32820"

# Optional attribute for futureproofing, currently no real usecase. Should be omitted or None when more then one toxfile is present.
Is_Singleton = None # "ExposeableTox"

# A tuple containing all modules to be iterable/accessable from a defined space.
Modules = ( PresetManager, Tweener, PresetDashboard, PresetCuelist, PresetChopMapper, TweenCHOP )

__all__ = [ "Minimum_TD_Version", "Is_Singleton", "Modules" ]