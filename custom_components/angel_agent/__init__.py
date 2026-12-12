"""The Angel Sudo Agent integration."""

import logging

import aiohttp

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceEntryType
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.typing import ConfigType

from .const import DOMAIN, ADDON_URL, REQUEST_TIMEOUT

_LOGGER = logging.getLogger(__name__)

PLATFORMS = []


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up the Angel Sudo Agent component."""
    hass.data.setdefault(DOMAIN, {})
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Angel Sudo Agent from a config entry."""
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entry.data

    # Registrar el servicio para enviar comandos
    async def handle_execute(call: ServiceCall) -> None:
        """Handle the service call to execute a command."""
        command = call.data.get("command")
        pin = call.data.get("pin")
        if not command or not pin:
            raise HomeAssistantError("Se requieren los campos 'command' y 'pin'.")

        payload = {"pin": pin, "command": command}
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    ADDON_URL,
                    json=payload,
                    timeout=REQUEST_TIMEOUT,
                ) as response:
                    if response.status != 200:
                        text = await response.text()
                        raise HomeAssistantError(
                            f"Error del add-on ({response.status}): {text}"
                        )
                    result = await response.json()
                    _LOGGER.info("Comando ejecutado: %s -> %s", command, result)
        except aiohttp.ClientError as err:
            raise HomeAssistantError(f"No se pudo conectar con el add-on: {err}") from err

    hass.services.async_register(DOMAIN, "execute", handle_execute)

    # Crear un dispositivo ficticio para que la integración se vea en la UI
    device_info = DeviceInfo(
        identifiers={(DOMAIN, entry.entry_id)},
        name="Angel Sudo Agent",
        manufacturer="Angel",
        model="Sudo Agent Add-on",
        entry_type=DeviceEntryType.SERVICE,
    )
    # Nota: Para que el dispositivo aparezca, normalmente necesitas una entidad.
    # Como no tenemos entidades, lo registramos manualmente en el device registry.
    from homeassistant.helpers import device_registry as dr

    device_registry = dr.async_get(hass)
    device_registry.async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers=device_info["identifiers"],
        name=device_info["name"],
        manufacturer=device_info["manufacturer"],
        model=device_info["model"],
        entry_type=device_info["entry_type"],
    )

    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    # Eliminar el servicio al desinstalar
    hass.services.async_remove(DOMAIN, "execute")
    hass.data[DOMAIN].pop(entry.entry_id)
    return True