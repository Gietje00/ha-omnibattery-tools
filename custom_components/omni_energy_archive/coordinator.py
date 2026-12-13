"""HA adapter shared by YAML services and the management config entry."""
import asyncio
from types import SimpleNamespace
from homeassistant.core import Context
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.storage import Store
from homeassistant.helpers.service import async_register_admin_service
from homeassistant.helpers.event import async_track_time_interval
from homeassistant.const import EVENT_HOMEASSISTANT_STOP
from datetime import timedelta,datetime,timezone
from .queue import ActionQueue,INSTALL,MAINTENANCE
from . import DOMAIN
KEY=DOMAIN+"_coordinator"
VERSION="1.1.3"

async def get_queue(hass):
    lock=hass.data.setdefault(KEY+"_lock",asyncio.Lock())
    async with lock:
        if KEY in hass.data:return hass.data[KEY]
        store=Store(hass,1,"omni_tools_management")
        queue=ActionQueue(store.async_save,lambda coro:hass.async_create_background_task(coro,"OmniBattery Tools maintenance"))
        queue.restore(await store.async_load())
        hass.data[KEY]=queue
        async def shutdown(event):await queue.stop()
        hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP,shutdown)
        return queue

async def admin(hass,context):
    if context is not None and context.user_id is not None:
        user=await hass.auth.async_get_user(context.user_id)
        if user is None or not user.is_admin:raise HomeAssistantError("Alleen beheerders mogen deze actie uitvoeren.")

def register(hass,queue,key,handler):
    queue.handlers[key]=handler
    async def service(call):
        await admin(hass,call.context)
        result=await asyncio.shield(queue.submit(key,call))
        if result["status"]!="Geslaagd":raise HomeAssistantError(result.get("detail",result["status"]))
    async_register_admin_service(hass,DOMAIN,key,service)

async def setup_management(hass,entry):
    queue=await get_queue(hass)
    async def reevaluate(call):
        entity="sensor.omni_laadplanning_status"
        before=hass.states.get(entity)
        old=before.attributes.get("evaluation_time") if before else None
        context=getattr(call,"context",None)
        await hass.services.async_call("script","turn_on",{"entity_id":"script.omni_laadplanning_herberekenen"},blocking=True,context=context)
        # A script.turn_on return is not proof of completion.
        for _ in range(135):
            state=hass.states.get(entity)
            if state and state.state=="Laatst berekend" and state.attributes.get("evaluation_time") and state.attributes.get("evaluation_time")!=old:
                return "Evaluatie bevestigd: "+str(state.attributes["evaluation_time"])
            await asyncio.sleep(1)
        raise HomeAssistantError("Geen nieuwe bevestigde evaluatietijd binnen 135 seconden.")
    queue.handlers["reevaluate"]=reevaluate
    async def schedule(_now):
        if queue.busy or queue.closed or not hass.is_running:return
        opt=hass.config_entries.async_get_entry(entry.entry_id).options
        if opt.get("auto_dashboard",False) and queue.handlers.get("apply_dashboard"):
            row=queue.results.get("apply_dashboard",{})
            marker=queue.results.get("_auto_dashboard",{})
            if marker.get("version")!=VERSION:
                queue.results["_auto_dashboard"]={"version":VERSION,"status":"Aangevraagd"}
                await queue.persist()
                queue.submit("apply_dashboard",SimpleNamespace(context=Context()))
                return
        if opt.get("auto_import",False) and "import_history" in queue.handlers:
            row=queue.results.get("import_history",{})
            last=row.get("requested") or row.get("started") or row.get("ended")
            try: due=(datetime.now(timezone.utc)-datetime.fromisoformat(last)).total_seconds()>7*86400
            except (TypeError,ValueError):due=True
            if due:queue.submit("import_history",SimpleNamespace(context=Context()))
    entry.async_on_unload(async_track_time_interval(hass,schedule,timedelta(minutes=15)))
    return queue

def auto_backup_enabled(hass):
    entries=hass.config_entries.async_entries(DOMAIN)
    return not entries or entries[0].options.get("auto_backup",True)
