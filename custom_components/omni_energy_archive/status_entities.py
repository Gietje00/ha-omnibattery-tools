"""Diagnostic sensors on the same management device; no duplicate archive."""
from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.entity import EntityCategory
from homeassistant.core import callback
from .button import ToolsButton
from .queue import NAMES

class StatusSensor(SensorEntity):
    _attr_has_entity_name=True
    _attr_entity_category=EntityCategory.DIAGNOSTIC
    _attr_should_poll=False
    _attr_device_info=ToolsButton._attr_device_info
    _unrecorded_attributes=frozenset({"results","history","steps"})
    def __init__(self,queue,key):
        self.queue=queue
        self.key=key
        self.entity_id="sensor.omni_tools_"+key
        self._attr_unique_id="omni_tools_status_"+key
        self._attr_name={"actie":"Actiestatus","stappenplan":"Stappenplan","geschiedenis":"Actiegeschiedenis"}[key]
        self._attr_icon={"actie":"mdi:progress-clock","stappenplan":"mdi:format-list-checks","geschiedenis":"mdi:history"}[key]

    async def async_added_to_hass(self):
        self.queue.listeners.add(self.changed)
        self.async_on_remove(lambda:self.queue.listeners.discard(self.changed))
        self.changed()

    @callback
    def changed(self):
        s=self.queue.snapshot()
        current=s["current"]
        if self.key=="actie":
            self._attr_native_value=NAMES.get(current,current) if current else "Wachtrij" if s["queue"] else "Gereed"
            self._attr_extra_state_attributes={"current":current,"queue":[NAMES.get(k,k) for k in s["queue"]],"started":s["results"].get(current,{}).get("started"),"results":s["results"],"persistence_error":s["persistence_error"]}
        elif self.key=="stappenplan":
            p=s["plan"];self._attr_native_value=f'{p.get("done",0)}/{p.get("total",0)} · {p.get("status","Nog niet gestart")}'
            self._attr_extra_state_attributes=dict(p)
        else:
            h=s["history"];self._attr_native_value=h[-1]["status"] if h else "Nog niet uitgevoerd"
            self._attr_extra_state_attributes={"history":h[-20:],"last":h[-1] if h else None}
        self.async_write_ha_state()
