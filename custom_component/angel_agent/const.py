"""Constants for the Angel Sudo Agent integration."""

DOMAIN = "angel_agent"

# URL interna del add-on (dentro del contenedor de HA, el add-on es accesible por su slug)
ADDON_URL = "http://local_angel-sudo-agent:9999"

# Timeout para las peticiones HTTP al add-on
REQUEST_TIMEOUT = 10