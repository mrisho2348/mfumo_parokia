from .dashboard import *
from .users import *
from .settings import *
from .logs import *
from .parish_data import *
from .parish_management import *
from .asset_management import *
__all__ = [
    'admin_dashboard',
    'zone_list', 'zone_create', 'zone_edit', 'zone_delete',
    'community_list', 'community_create', 'community_edit', 'community_delete',
    'household_list', 'household_create', 'household_edit', 'household_delete',
    'member_list', 'member_create', 'member_edit', 'member_delete',
]
