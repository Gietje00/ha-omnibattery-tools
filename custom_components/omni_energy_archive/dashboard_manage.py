"""Explicit dashboard update via HA Lovelace API, never edit .storage."""
import copy,json,hashlib,time
from pathlib import Path
from .maintenance import atomic,migrate,archive_old_files
from .dashboard import patch
def fingerprint(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def validate_config(value):
    if not isinstance(value,dict) or not isinstance(value.get('views'),list) or not any(v.get('path')=='vandaag' for v in value['views'] if isinstance(v,dict)):raise RuntimeError('Geen geldig OmniBattery-dashboard')
    return value
def save_journal(folder,before,after):
    folder.mkdir(parents=True,exist_ok=True)
    file=folder/f'update-{time.time_ns()}.json'
    atomic(file,json.dumps({'before':before,'after_hash':fingerprint(after)},ensure_ascii=False,indent=2).encode())
    return file
def read_restore(folder,current):
    entries=sorted(folder.glob('update-*.json'))
    if not entries:raise RuntimeError('Geen dashboard-back-up')
    file=entries[-1];journal=json.loads(file.read_text())
    if fingerprint(current)!=journal['after_hash']:raise RuntimeError('Dashboard is gewijzigd sinds laatste update; herstel geweigerd')
    return file,validate_config(journal['before'])
async def manage(hass,operation):
    root=Path(hass.config.path())
    if operation=='archive_old_files':
        plan=await hass.async_add_executor_job(archive_old_files,root)
        return {'plan':plan}
    if operation=='check_files':
        plan=await hass.async_add_executor_job(migrate,root)
        return {'plan':plan}
    from homeassistant.components.lovelace.const import LOVELACE_DATA
    from homeassistant.components.lovelace.dashboard import LovelaceStorage
    data=hass.data.get(LOVELACE_DATA)
    dashboard=getattr(data,'dashboards',{}).get('dashboard-omnibattery')
    if not isinstance(dashboard,LovelaceStorage):raise RuntimeError('Opslagdashboard niet gevonden; gebruik dashboardvoorstel')
    current=validate_config(copy.deepcopy(await dashboard.async_load(False)))
    folder=root/'omnibattery'/'dashboards'/'updates'
    if operation=='apply_dashboard':
        from .dashboard import find_phone_path
        phone_path=await hass.async_add_executor_job(find_phone_path,root)
        new,notes=await hass.async_add_executor_job(patch,current,phone_path)
        validate_config(new)
        if new==current:return {'message':'Dashboard al actueel'}
        journal=await hass.async_add_executor_job(save_journal,folder,current,new)
    elif operation=='restore_dashboard':
        journal,new=await hass.async_add_executor_job(read_restore,folder,current)
        notes=['Vorige dashboardconfiguratie hersteld']
    else:raise RuntimeError('Onbekende actie')
    if fingerprint(await dashboard.async_load(False))!=fingerprint(current):raise RuntimeError('Dashboard tussentijds gewijzigd; niets opgeslagen')
    await dashboard.async_save(new)
    if fingerprint(await dashboard.async_load(False))!=fingerprint(new):raise RuntimeError('Dashboardcontrole na opslaan mislukt')
    if operation=='restore_dashboard':await hass.async_add_executor_job(journal.rename,journal.with_suffix('.restored'))
    return {'journal':str(journal),'changes':notes}
