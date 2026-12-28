"""OmniBattery Tools – YAML archive plus optional config-entry management device."""
DOMAIN = "omni_energy_archive"
VERSION = "1.1.7"


async def async_setup(hass, config):
    """The legacy sensor platform remains the sole owner of archive data."""
    return True

async def async_setup_entry(hass, entry):
    """Set up management, live flow and outage entities; never start another archive."""
    from homeassistant.const import Platform
    from .coordinator import setup_management
    await setup_management(hass,entry)
    await hass.config_entries.async_forward_entry_setups(entry, [Platform.BUTTON, Platform.BINARY_SENSOR, Platform.SENSOR])
    return True

async def async_unload_entry(hass, entry):
    """Unloading management has no effect on the YAML archive."""
    from homeassistant.const import Platform
    return await hass.config_entries.async_unload_platforms(entry, [Platform.BUTTON, Platform.BINARY_SENSOR, Platform.SENSOR])
