# 🧩 Angel Sudo Agent - Integración para Home Assistant

<div align="center">
  <img src="angel.png" alt="Angel Logo" width="200">
  <p><b>Controla tu Add-on Angel Sudo Agent directamente desde Home Assistant</b></p>
  
[![Abrir en Home Assistant](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DIAZGZA&repository=angel_agent&category=integration)

> **Créditos:** Este proyecto es una adaptación del trabajo original de **[@carlostkd](https://github.com/carlostkd)**. Repositorio original: [https://github.com/carlostkd/Angel](https://github.com/carlostkd/Angel).

---

## 📖 ¿Qué es esta integración?

Esta integración personalizada (`angel_agent`) complementa al **Add-on Angel Sudo Agent**. Mientras que el add-on se encarga de ejecutar los comandos como root, esta integración se encarga de:

-   **Mostrar el add-on como un dispositivo** en Home Assistant (Ajustes > Dispositivos y Servicios).
-   **Exponer un servicio** (`angel_agent.execute`) que puedes usar en automatizaciones para enviar comandos al add-on de forma programática.
-   **Proporcionar una interfaz** para verificar que el add-on está funcionando correctamente.

---

## 🚀 Instalación

### Opción 1: Marketplace / HACS (Recomendado)

[![Añadir repositorio a Home Assistant](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DIAZGZA&repository=angel_agent&category=integration)

**Pasos manuales:**
1. Ve a **Ajustes > Marketplace** (o HACS en versiones anteriores).
2. Pulsa los tres puntos y selecciona **Repositorios personalizados**.
3. Añade la URL: `https://github.com/DIAZGZA/angel_agent`
4. Categoría: **Integration**.
5. Busca **Angel Sudo Agent**, instálalo y reinicia Home Assistant.
6. Ve a **Ajustes > Dispositivos y Servicios > Añadir integración** y busca **Angel Sudo Agent**.

### Opción 2: Instalación Manual
1. Descarga la carpeta `custom_components/angel_agent` de este repositorio.
2. Cópiala a la carpeta `config/custom_components/` de tu Home Assistant.
3. Reinicia Home Assistant.
4. Añade la integración desde **Ajustes > Dispositivos y Servicios**.
