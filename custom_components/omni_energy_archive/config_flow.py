"""Single, non-invasive management entry for an existing YAML installation."""
from homeassistant import config_entries
from homeassistant.core import callback
from .options import ToolsOptions
from . import DOMAIN

class OmniBatteryToolsConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return ToolsOptions()

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id("omni_tools_management")
        self._abort_if_unique_id_configured()
        if self._async_current_entries():
            return self.async_abort(reason="already_configured")
        if user_input is not None:
            return self.async_create_entry(title="OmniBattery Tools", data={})
        return self.async_show_form(step_id="user")
