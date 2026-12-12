# 🧩 Angel Sudo Agent - Integración para Home Assistant

<div align="center">
  <img src="angel.png" alt="Angel Logo" width="200">
  <p><b>Controla tu Add-on Angel Sudo Agent directamente desde Home Assistant</b></p>
  
  [![HACS](https://img.shields.io/badge/HACS-Custom-orange.svg?style=for-the-badge&logo=home-assistant)](https://github.com/DIAZGZA/Angel)
  [![License](https://img.shields.io/badge/License-Open%20Source-green?style=for-the-badge)](LICENSE)
</div>

> **Créditos:** Este proyecto es una adaptación del trabajo original de **[@carlostkd](https://github.com/carlostkd)**. Repositorio original: [https://github.com/carlostkd/Angel](https://github.com/carlostkd/Angel).

---

## 📖 ¿Qué es esta integración?

Esta integración personalizada (`angel_agent`) complementa al **Add-on Angel Sudo Agent**. Mientras que el add-on se encarga de ejecutar los comandos como root, esta integración se encarga de:

-   **Mostrar el add-on como un dispositivo** en Home Assistant (Ajustes > Dispositivos y Servicios).
-   **Exponer un servicio** (`angel_agent.execute`) que puedes usar en automatizaciones para enviar comandos al add-on de forma programática.
-   **Proporcionar una interfaz** para verificar que el add-on está funcionando correctamente.

---

## 🚀 Instalación

### Opción 1: Añadir el repositorio a HACS (Recomendado)

Si tienes **HACS** instalado, puedes añadir este repositorio como repositorio personalizado de integraciones con un solo clic:

[![Añadir a HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=DIAZGZA&repository=Angel&category=integration)

**Pasos manuales:**
1. Abre **HACS** en Home Assistant.
2. Ve a **Integraciones** y haz clic en los **tres puntos** (arriba a la derecha).
3. Selecciona **Repositorios personalizados**.
4. Añade la URL de este repositorio:
   ```text
   https://github.com/DIAZGZA/Angel
