# Tareas - Sistema de Captura de Pagos

## Estado General
- **Fase:** Listo para Configuración
- **Última actualización:** 2026-09-24
- **Planning:** ✅ Completado
- **Estructura Python:** ✅ Completada
- **Documentación:** ✅ Completada
- **Código funcional:** ✅ 100% Listo

---

## 📋 Tareas

### 1. Planning & Requerimientos
- [X] Completar `planning.md` con información del proyecto
- [X] Definir palabras clave para buscar correos
- [X] Confirmar estructura de datos en Sheets
- [X] Definir reglas de categorización

### 2. Configuración Gmail & Google Sheets (Tu turno)
- [ ] Obtener contraseña de app de Gmail (paso 2️⃣ en PROXIMOS_PASOS.md)
- [ ] Descargar credentials.json de Google Cloud (paso 3️⃣)
- [ ] Configurar .env con tus datos (paso 4️⃣)
- [ ] Verificar con test_setup.py (paso 5️⃣)
- [ ] Prueba manual: `python src/main.py` (paso 6️⃣)

### 3. Desarrollo - Backend
- [X] Crear estructura del proyecto Python
- [X] Instalar dependencias (`requirements.txt`)
- [X] Desarrollar módulo de conexión Gmail (IMAP)
- [X] Desarrollar parser de correos (regex)
- [X] Desarrollar módulo de categorización
- [X] Desarrollar integración Google Sheets

### 3b. Correcciones tras primera prueba real (2026-09-24)
- [X] Búsqueda IMAP usaba remitente incorrecto → ahora `notificacionesbcp.com.pe` (52 correos en 30 días)
- [X] Correos BCP son solo HTML → se convierte HTML a texto antes de parsear
- [X] Hora AM/PM se ignoraba → corregido (06:52 PM = 18:52)
- [X] Google pedía autorizar en cada ejecución → token guardado en `token.json`
- [X] Duplicados con ejecución diaria → dedup por fecha + monto + concepto
- [X] Categorías ajustadas a comercios reales (Plaza Vea, Tambo, Temu, chifas, Plin, etc.)
- [X] Prueba en seco: 37/52 correos parseados; los 15 restantes son transferencias, estados de cuenta y retiros de wardadito (no se registran)
- [ ] Decidir si registrar también transferencias a terceros y retiros de wardadito

### 3c. Ejecución diaria (2026-09-24) ✅
- [X] Primera carga: 37/37 pagos escritos en Sheets
- [X] `run.sh` como punto de entrada (log en `logs/last_run.log`)
- [X] Tarea de Windows "Seguidor de Pagos" diaria 21:00 (cambiada desde 09:00) → `wsl.exe ... run.sh` (cron de WSL no sirve: WSL se apaga sin terminal abierta)
- [X] Prueba desde el Programador de tareas: sin navegador, 0 duplicados

### 3d. 100% automático en la nube (2026-09-24) ✅
- [X] Cuenta de servicio de Google (no caduca; el token OAuth en modo prueba caducaba a los 7 días)
- [X] Repositorio privado Elvis1219BS/seguidor-de-pagos + workflow `diario.yml` (21:00 Lima)
- [X] Secrets cargados; primera ejecución en GitHub OK (0 duplicados)
- [X] Tarea de Windows eliminada: ya no depende de la PC

### 4. Desarrollo - Testing
- [ ] Pruebas unitarias de parsing
- [ ] Pruebas de conexión Gmail
- [ ] Pruebas de escritura en Sheets
- [ ] Pruebas de deduplicación
- [ ] Testing end-to-end

### 5. Automatización
- [ ] Crear script de ejecución
- [ ] Configurar ejecución automática (scheduler)
- [ ] Agregar logging
- [ ] Documentar uso

### 6. Deployment
- [ ] Crear README.md con instrucciones
- [ ] Crear `.env.example` para configuración
- [ ] Testing final en ambiente real
- [ ] ✅ Listo para usar

---

## 📝 Especificaciones del Proyecto
- **Correos:** BCP (notificaciones@notificacionesbcp.com.pe)
- **Tipos:** Yape (ingresos) + Tarjeta de crédito (egresos)
- **Ejecución:** Diaria (9:00 AM)
- **Sheet:** https://docs.google.com/spreadsheets/d/1JaOAFHGb1nWzQWd4_VneRmkoFE1TkJt_wO5Z9H4w9o8
- Python 3.8+
- Librerías: `google-auth`, `google-api-python-client`, `imapclient`, `python-dotenv`

## 📁 Estructura del Proyecto

```
seguidor-de-pagos/
├── src/
│   ├── __init__.py
│   ├── config.py              # Configuración desde .env
│   ├── gmail_client.py        # Cliente IMAP para Gmail
│   ├── payment_parser.py      # Parser de correos (regex)
│   ├── categorizer.py         # Categorización automática
│   ├── sheets_client.py       # Integración Google Sheets
│   └── main.py                # Script principal (orquestador)
├── .env.example               # Template de configuración
├── .env                       # Tu configuración (crear)
├── .gitignore
├── requirements.txt           # Dependencias Python
├── README.md                  # Documentación completa
├── PROXIMOS_PASOS.md         # Guía de instalación paso a paso
├── planning.md                # Especificaciones del proyecto
├── tareas.md                  # Este archivo
├── test_setup.py              # Script de verificación
└── setup_cron.sh              # Automatización en Linux/Mac
```

## ⏭️ Próximo paso: Lee PROXIMOS_PASOS.md para instalar
