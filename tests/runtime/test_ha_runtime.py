"""Runtime smoke tests against real Home Assistant Core, not Entity stubs."""
import asyncio
import importlib
import logging
import tempfile
import unittest
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch

from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.components.button import ButtonEntity
from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.components.sensor import SensorEntity

from custom_components.omni_energy_archive import DOMAIN, VERSION
from custom_components.omni_energy_archive import button, binary_sensor, sensor
from custom_components.omni_energy_archive.device import management_device_info
from custom_components.omni_energy_archive.management import ACTIONS
from custom_components.omni_energy_archive.queue import ActionQueue
from custom_components.omni_energy_archive.status_entities import StatusSensor, STATUS_KEYS


class RuntimeTests(unittest.IsolatedAsyncioTestCase):
    async def test_real_runtime_imports(self):
        self.assertEqual(version("homeassistant"), "2026.11.3")
        for module in ("button", "binary_sensor", "sensor", "status_entities",
                       "coordinator", "config_flow", "options", "outage_options"):
            self.assertIsNotNone(importlib.import_module(
                "custom_components.omni_energy_archive." + module))
        self.assertTrue(issubclass(button.ToolsButton, ButtonEntity))
        self.assertTrue(issubclass(binary_sensor.GridOutage, BinarySensorEntity))
        self.assertTrue(issubclass(StatusSensor, SensorEntity))

    async def test_shared_metadata_is_not_an_entity_descriptor(self):
        q = ActionQueue(AsyncMock())
        b = button.ToolsButton(ACTIONS[0], q)
        outage = binary_sensor.GridOutage(SimpleNamespace(entry_id="runtime"))
        for e in (b, outage):
            self.assertIsInstance(e.device_info, DeviceInfo)
            self.assertEqual(e.device_info.identifiers, {(DOMAIN, "management")})
            self.assertEqual(e.device_info.sw_version, VERSION)
        a = management_device_info()
        a.identifiers.clear()
        self.assertEqual(management_device_info().identifiers, {(DOMAIN, "management")})
        self.assertEqual(outage.entity_id, "binary_sensor.omni_tools_stroomstoring")
        self.assertEqual(outage.unique_id, "omni_tools_outage_v1")

    async def test_platform_setup_submits_all_real_entities(self):
        # Real HA Core and service registration. Capture the entity-platform
        # callback boundary; no external devices, no user's DB, no hardware actions.
        with tempfile.TemporaryDirectory() as root:
            hass = HomeAssistant(root)
            hass.config_entries = SimpleNamespace(async_entries=lambda domain: [])
            entry = SimpleNamespace(entry_id="runtime", async_on_unload=Mock(), options={})
            q = ActionQueue(AsyncMock())
            buttons, binary, sensors = [], [], []
            with patch.object(button, "get_queue", AsyncMock(return_value=q)):
                await button.async_setup_entry(hass, entry, buttons.extend)
            await binary_sensor.async_setup_entry(hass, entry, binary.extend)
            with patch.object(sensor, "get_queue", AsyncMock(return_value=q)):
                await sensor.async_setup_platform(hass, {}, sensors.extend)
                await sensor.async_setup_platform(hass, {}, sensors.extend)
            self.assertEqual(len(buttons), 16)
            self.assertEqual(len(binary), 1)
            self.assertEqual(len(sensors), 92)
            self.assertEqual({e.entity_id for e in buttons},
                             {"button.omni_tools_" + a.key for a in ACTIONS})
            self.assertEqual({e.entity_id for e in sensors if isinstance(e, StatusSensor)},
                             {"sensor.omni_tools_" + key for key in STATUS_KEYS})
            archive = [e for e in sensors if isinstance(e, sensor.ArchiveSensor)]
            self.assertEqual(len(archive), 88)
            self.assertEqual({e.entity_id for e in archive},
                             {"sensor.omni_archief_" + k for k in sensor.build_archive_sensors()})
            entities = buttons + binary + sensors
            self.assertEqual(len({e.entity_id for e in entities}), len(entities))
            self.assertEqual(len({e.unique_id for e in entities}), len(entities))
            self.assertTrue(hass.services.has_service(DOMAIN, "simulate_outage"))
            self.assertTrue(hass.services.has_service(DOMAIN, "backup"))
            self.assertTrue((Path(root) / "omni_energy_archive" / "energy.sqlite3").is_file())
            self.assertFalse(binary[0].available)
            self.assertFalse(binary[0].is_on)
            # The isolated core never started; no startup import or device action.
            await hass.async_block_till_done()

    async def test_live_status_properties(self):
        q = ActionQueue(AsyncMock())
        for key in STATUS_KEYS:
            entity = StatusSensor(q, key)
            self.assertEqual(entity.unique_id, "omni_tools_status_" + key)
            self.assertEqual(entity.entity_id, "sensor.omni_tools_" + key)
            self.assertIsNone(entity.device_info)  # legacy YAML platform
            with patch.object(entity, "async_write_ha_state") as write:
                with patch("custom_components.omni_energy_archive.status_entities.checks", return_value=[]):
                    entity.changed()
                    self.assertIsNotNone(entity.native_value)
                    self.assertIsInstance(entity.extra_state_attributes, dict)
                    write.assert_called_once()

if __name__ == "__main__":
    unittest.main()
