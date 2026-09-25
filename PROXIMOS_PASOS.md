# 📋 Próximos Pasos - Configuración e Instalación

## ✅ Ya completado

- ✅ Código Python 100% funcional
- ✅ Estructura de módulos lista
- ✅ Documentación de instalación
- ✅ Sistema de logging

## 🔧 Pasos que DEBES hacer ahora

### 1️⃣ Instalar dependencias (5 min)

```bash
cd seguidor-de-pagos

# Crear entorno virtual (recomendado)
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar paquetes
pip install -r requirements.txt
```

### 2️⃣ Obtener contraseña de app de Gmail (5 min)

1. Ve a https://myaccount.google.com/security
2. Activa **Verificación en dos pasos** si no lo hiciste
3. Ve a https://myaccount.google.com/apppasswords
4. Selecciona: **Mail** + **Windows Computer** (o tu SO)
5. **Copia la contraseña de 16 caracteres** que genera Google

### 3️⃣ Configurar credenciales de Google Sheets (10 min)

1. Ve a https://console.cloud.google.com
2. **Crear proyecto nuevo**
3. Buscar "Google Sheets API" → **Habilitar**
4. Ir a **Credenciales** → **Crear credenciales**
   - Tipo: **OAuth 2.0**
   - Aplicación: **Aplicación de escritorio**
5. **Descargar** el JSON
6. Renombrar a `credentials.json` y poner en la carpeta del proyecto

### 4️⃣ Configurar archivo `.env` (5 min)

```bash
# Copiar template
cp .env.example .env

# Editar .env con tus datos
nano .env  # o tu editor favorito
```

Completa con:
```env
GMAIL_USER=tu_correo@gmail.com
GMAIL_PASSWORD=xxxx xxxx xxxx xxxx  # Del paso 2️⃣
GOOGLE_SHEET_ID=1JaOAFHGb1nWzQWd4_VneRmkoFE1TkJt_wO5Z9H4w9o8
GOOGLE_SHEET_NAME=Pagos
```

### 5️⃣ Verificar instalación (2 min)

```bash
python test_setup.py
```

Debe mostrar todos los checks en verde ✅

### 6️⃣ Prueba manual (5 min)

```bash
python src/main.py
```

Revisa los logs:
```bash
tail -f logs/payment_tracker.log
```

## 🎯 Después de verificar que funciona

### Para Linux/Mac - Automatizar con cron

```bash
bash setup_cron.sh
```

Esto configura ejecución automática **cada día a las 9:00 AM**

Para editar o verificar:
```bash
crontab -e
```

### Para Windows - Automatizar con Task Scheduler

1. Abre **Task Scheduler**
2. **Nueva tarea básica**
3. **Nombre:** Seguidor de Pagos
4. **Activador:** Diaria a las 9:00 AM
5. **Acción:**
   - Programa: `C:\ruta\venv\Scripts\python.exe`
   - Argumentos: `C:\ruta\src\main.py`

## 🚨 Posibles problemas y soluciones

### ❌ "ModuleNotFoundError: No module named 'google'"
```bash
pip install -r requirements.txt
```

### ❌ "Login failed" (Gmail)
- ✅ Verifica que sea la **contraseña de app**, no tu contraseña normal
- ✅ En Gmail, verifica que **IMAP esté habilitado**
- ✅ Espera 5 minutos después de crear la contraseña de app

### ❌ "Invalid credentials" (Google Sheets)
- ✅ Verifica que `credentials.json` esté en la carpeta raíz
- ✅ Que tenga permisos de lectura (`chmod 644 credentials.json`)

### ⚠️ "No encuentra correos"
- ✅ Verifica que los correos existan en Gmail (check INBOX)
- ✅ En `planning.md` dice 7 días, puedes aumentar si necesitas histórico

## 📊 ¿Cómo verificar que funciona?

1. **Manualmente:** Ejecuta `python src/main.py`
2. **Revisa los logs:** `tail -f logs/payment_tracker.log`
3. **Abre tu Google Sheet:** Deberías ver nuevos pagos

## ✨ Personalizaciones (Opcional)

### Cambiar categorías
Edita `src/categorizer.py` - sección `CATEGORIES`

### Cambiar palabras clave de búsqueda
Edita `.env` - variable `SEARCH_KEYWORDS`

### Cambiar frecuencia de ejecución
Edita el cron job con `crontab -e`

---

## 📞 Si necesitas ayuda

1. **Revisa README.md** - Troubleshooting section
2. **Revisa logs:** `logs/payment_tracker.log`
3. **Verifica `.env`** - Todos los campos deben estar llenos

---

**¡Suerte! En ~30 minutos tendrás todo funcionando. 🚀**
