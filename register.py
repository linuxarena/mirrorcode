from typing import TYPE_CHECKING

from ct_setting_sdk.registration import environment

if TYPE_CHECKING:
    from ct_setting_sdk.env.environment import ControlEnvironment


@environment("mirrorcode")
def mirrorcode() -> "ControlEnvironment":
    from setting import mirrorcode_config

    return mirrorcode_config
