# 💰 Seguidor de Pagos Yape & Tarjeta

Sistema automático para capturar pagos de Yape y Tarjeta de Crédito (BCP) desde correos y guardarlos en Google Sheets.

## ✨ Características

- ✅ Lee correos de notificaciones del BCP (IMAP)
- ✅ Extrae pagos de Yape (ingresos) y Tarjeta (egresos)
- ✅ Categorización automática
- ✅ Escribe directamente en Google Sheets
- ✅ Evita duplicados
- ✅ Ejecución semanal automatizada
- ✅ Logging detallado

## 🛠️ Instalación

### 1. Clonar o descargar el proyecto

```bash
cd seguidor-de-pagos
```

### 2. Crear entorno virtual (recomendado)

```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar credenciales

#### 📧 Gmail (IMAP)

Gmail requiere una **contraseña específica de aplicación**:

1. Habilitar 2FA en tu cuenta Google: https://myaccount.google.com/security
2. Generar contraseña de app: https://myaccount.google.com/apppasswords
   - Selecciona: Mail + Windows Computer (o tu dispositivo)
   - Copia la contraseña generada

#### 📊 Google Sheets

1. Ir a [Google Cloud Console](https://console.cloud.google.com/)
2. Crear un nuevo proyecto
3. Habilitar **Google Sheets API**
4. Crear credenciales → OAuth 2.0 → Desktop application
5. Descargar JSON y renombrar a `credentials.json`
6. Poner en la carpeta raíz del proyecto

### 5. Configurar `.env`

Copia `.env.example` a `.env` y completa:

```bash
cp .env.example .env
```

Edita `.env`:

```env
GMAIL_USER=tu_correo@gmail.com
GMAIL_PASSWORD=tu_contraseña_app_gmail
GOOGLE_SHEET_ID=1JaOAFHGb1nWzQWd4_VneRmkoFE1TkJt_wO5Z9H4w9o8
GOOGLE_SHEET_NAME=Pagos
SEARCH_KEYWORDS=YAPE,BCP,Tarjeta
```

**Nota:** El `GOOGLE_SHEET_ID` se obtiene de la URL:
```
https://docs.google.com/spreadsheets/d/[AQUI_VA_EL_ID]/edit
```

## 🚀 Uso

### Ejecución manual

```bash
python src/main.py
```

### Ejecución automática (Semanal)

#### En Linux/Mac (Cron)

```bash
crontab -e
```

Agrega la línea (cada día a las 9:00 AM):

```
0 9 * * * cd /ruta/a/seguidor-de-pagos && /usr/bin/python3 src/main.py >> logs/payment_tracker.log 2>&1
```

#### En Windows (Task Scheduler)

1. Abre **Task Scheduler**
2. Crear tarea básica
3. Nombre: "Seguidor de Pagos"
4. Activadores: Diaria a las 9:00 AM
5. Acción: `C:\ruta\venv\Scripts\python.exe` 
6. Argumentos: `C:\ruta\src\main.py`

## 📋 Estructura de datos en Google Sheets

| Fecha | Monto | Tipo | Concepto | Categoría | Remitente |
|-------|-------|------|----------|-----------|-----------|
| 2026-09-24T12:25:00 | 79.00 | Yape | Yapeo de Phocco Caceres | Ingreso | Phocco Caceres |
| 2026-09-24T18:52:00 | 179.00 | Tarjeta | VM*NEOVISION | Compra | VM*NEOVISION |

## 🏷️ Categorías automáticas

- **Ingreso** - Yape recibido
- **Compra** - Tiendas, supermercados
- **Servicios** - Telefonía, internet, agua, luz
- **Alimentación** - Restaurantes, cafés
- **Transporte** - Uber, taxi
- **Salud** - Farmacias, hospitales
- **Entretenimiento** - Cine, streaming
- **Otros** - No clasificado

Para agregar más categorías, edita `src/categorizer.py`

## 📝 Logs

Los logs se guardan en `logs/payment_tracker.log`:

```bash
tail -f logs/payment_tracker.log
```

## 🐛 Troubleshooting

### ❌ Error: "Login failed"
- Verifica que sea la contraseña de app de Gmail, no la contraseña normal
- Asegúrate que IMAP esté habilitado en Gmail

### ❌ Error: "Invalid credentials"
- Verifica que `credentials.json` esté en la carpeta raíz
- Regenera las credenciales en Google Cloud Console

### ⚠️ No encuentra correos
- Verifica que los correos existan en Gmail
- Aumenta el número de días en el parámetro `days`
- Revisa que las palabras clave coincidan

## 📞 Soporte

Para dudas o problemas:
1. Revisa `logs/payment_tracker.log`
2. Verifica la configuración en `.env`
3. Asegúrate de tener acceso a Gmail y Google Sheets

## 📄 Licencia

MIT - Libre para usar y modificar

---

**Made with ❤️ for managing your finances**
