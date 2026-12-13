"""Management buttons on one device; existing services remain authoritative."""
import asyncio
from homeassistant.components.button import ButtonEntity
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import EntityCategory
from homeassistant.core import callback
from homeassistant.exceptions import HomeAssistantError
from .management import ACTIONS, DOMAIN, dispatch

async def async_setup_entry(hass, entry, async_add_entities):
    lock = asyncio.Lock()
    async_add_entities([ToolsButton(action, lock) for action in ACTIONS])

class ToolsButton(ButtonEntity):
    _attr_has_entity_name = True
    _attr_entity_category = EntityCategory.CONFIG
    _attr_should_poll = False
    _attr_device_info = DeviceInfo(
        identifiers={(DOMAIN, "management")},
        name="OmniBattery Tools",
        manufacturer="OmniBattery Tools",
        model="Energiearchief en beheer",
        sw_version="1.1.2",
    )

    def __init__(self, action, lock):
        self.action = action
        self.lock = lock
        self._press_context = None
        self._attr_name = action.name
        self._attr_icon = action.icon
        self._attr_unique_id = "omni_tools_button_" + action.key
        self.entity_id = "button.omni_tools_" + action.key
        self._attr_extra_state_attributes = {"last_result": "nog niet uitgevoerd"}

    @callback
    def async_set_context(self, context):
        super().async_set_context(context)
        self._press_context = context

    async def async_press(self):
        context = self._press_context
        self._press_context = None
        # The button timestamp only records a press, not the result.
        # Do not let a rejected non-admin request alter the result attributes.
        if context is not None and context.user_id is not None:
            user = await self.hass.auth.async_get_user(context.user_id)
            if user is None or not user.is_admin:
                raise HomeAssistantError("Alleen beheerders mogen deze actie uitvoeren.")
        if self.lock.locked():
            raise HomeAssistantError("Er wordt al een beheeractie uitgevoerd.")
        self._attr_extra_state_attributes = {"last_result": "aangevraagd"}
        self.async_write_ha_state()
        try:
            await dispatch(self.hass, self.action, context, self.lock)
        except Exception as exc:
            self._attr_extra_state_attributes = {"last_result": "fout", "error": str(exc)}
            self.async_write_ha_state()
            raise HomeAssistantError(str(exc)) from exc
        # A service call may only request a background script or produce an
        # unavailable forecast; its own status sensor remains authoritative.
        self._attr_extra_state_attributes = {"last_result": "actie afgehandeld"}
        self.async_write_ha_state()
