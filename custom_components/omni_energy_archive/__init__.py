"""OmniBattery Tools – YAML archive plus optional config-entry management device."""
DOMAIN = "omni_energy_archive"


async def async_setup(hass, config):
    """The legacy sensor platform remains the sole owner of archive data."""
    return True

async def async_setup_entry(hass, entry):
    """Set up management buttons only; never start another archive."""
    from homeassistant.const import Platform
    await hass.config_entries.async_forward_entry_setups(entry, [Platform.BUTTON])
    return True

async def async_unload_entry(hass, entry):
    """Unloading management has no effect on the YAML archive."""
    from homeassistant.const import Platform
    return await hass.config_entries.async_unload_platforms(entry, [Platform.BUTTON])
