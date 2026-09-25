# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Qué es

Script Python que lee por IMAP las notificaciones del BCP en Gmail, extrae pagos (Yape recibidos y consumos con Tarjeta de Crédito), los categoriza y los agrega a una Google Sheet. Corre a diario. El usuario escribe en español; `planning.md` tiene los requisitos originales y `tareas.md` es el registro de progreso que se debe mantener actualizado tras cada cambio relevante.

## Comandos

Todos los comandos se ejecutan desde la raíz del proyecto: `.env`, `credentials.json`, `token.json` y `logs/` se resuelven con rutas relativas al directorio actual.

```bash
source venv/bin/activate
pip install -r requirements.txt
python src/main.py          # ejecución completa: Gmail -> parse -> Sheets
./run.sh                    # igual que la tarea programada; salida en logs/last_run.log
python test_setup.py        # verifica dependencias, .env y credenciales
```

No hay suite de tests. Para probar cambios en el parser o el categorizador **sin escribir en la hoja**, se hace una pasada en seco sobre correos reales:

```bash
venv/bin/python - <<'EOF'
import os, logging; logging.disable(logging.CRITICAL)
from dotenv import load_dotenv; load_dotenv()
from src.gmail_client import GmailClient
from src.payment_parser import PaymentParser
from src.categorizer import Categorizer
g = GmailClient(os.getenv("GMAIL_USER"), os.getenv("GMAIL_PASSWORD")); g.connect()
for e in g.get_recent_emails([], days=30):
    p = PaymentParser.parse_email(e["body"], e["subject"])
    print(Categorizer.categorize(p) if p else f"SKIP {e['subject'][:60]}")
g.disconnect()
EOF
```

`python src/main.py` escribe en la hoja real del usuario; no ejecutarlo para probar a menos que el filtro de duplicados esté verificado.

## Arquitectura

`src/main.py` orquesta: `GmailClient` → `PaymentParser` → `Categorizer` → `SheetsClient`. `src/config.py` carga `.env` (`GMAIL_USER`, `GMAIL_PASSWORD`, `GOOGLE_SHEET_ID`, `GOOGLE_SHEET_NAME`, `SEARCH_DAYS`).

- **`gmail_client.py`**: IMAP con contraseña de aplicación de Gmail (no OAuth). Busca `FROM notificacionesbcp.com.pe` desde hace `SEARCH_DAYS` días. El parámetro `keywords` no se usa en la búsqueda. **Los correos del BCP son solo `text/html`**: `html_to_text()` los convierte a texto con saltos de línea, y los regex del parser dependen de ese formato.
- **`payment_parser.py`**: un regex por tipo de correo (`YAPE_RE`, `CARD_RE`) más `DATE_RE` compartido. Las fechas vienen en español (`setiembre`/`septiembre`) con AM/PM (`06:52 PM` → 18:52). Devuelve un dict `{fecha (ISO), monto, tipo, concepto, remitente}` o `None`. Para agregar un nuevo tipo de correo, crear un `parse_x` y encadenarlo en `parse_email`.
- **`categorizer.py`**: Yape siempre es `Ingreso`. En lo demás gana la primera categoría de `CATEGORIES` (el orden del dict importa) cuyo keyword aparece en concepto+remitente en minúsculas; si ninguno coincide, `Otros`. Los keywords están ajustados a comercios reales del usuario (PVEA, TAMBO, TEMU, PLIN-, etc.).
- **`sheets_client.py`**: si existe `service_account.json`, usa la cuenta de servicio (`seguidor-pagos@gestorgastos-509702.iam.gserviceaccount.com`, con permiso de Editor en la hoja). Es el modo principal, tanto en GitHub como en local. El respaldo es OAuth de escritorio con `credentials.json` + `token.json`, pero la app OAuth está en modo prueba y en ese modo el token caduca a los 7 días, así que no sirve para ejecuciones desatendidas.

### Deduplicación (importante)

La tarea diaria vuelve a leer los últimos `SEARCH_DAYS` días, así que el filtro de duplicados es lo único que evita filas repetidas. La clave es `payment_key(fecha, monto, concepto)` en `main.py`, con el monto normalizado a `:.2f`. Para que la clave coincida con lo que devuelve Sheets:
- las filas se escriben con `valueInputOption="RAW"` (la fecha queda como texto ISO y no se reformatea);
- se leen con `valueRenderOption="UNFORMATTED_VALUE"`.

Si se cambia el formato o el orden de las columnas (`Fecha, Monto, Tipo, Concepto, Categoría, Remitente`), o el modo de escritura/lectura, hay que actualizar `payment_key` y la lectura de filas existentes en `main.py`.

## Programación diaria

Corre en **GitHub Actions** (`.github/workflows/diario.yml`) en el repositorio privado `git@github.com:Elvis1219BS/seguidor-de-pagos.git`, sin depender de la PC del usuario. El cron es `0 5 * * *` en UTC, que equivale a las 00:00 (medianoche) de Lima (UTC-5). Para cambiar la hora, se edita ese cron (hora de Lima + 5), se hace commit y push. El usuario a veces edita desde la web de GitHub: ejecutar `git pull` antes de modificar algo en local. El workflow usa `SEARCH_DAYS=7`; el `.env` local puede tener otro valor.

- Credenciales en *secrets* del repositorio: `GMAIL_USER`, `GMAIL_PASSWORD`, `GOOGLE_SHEET_ID`, `GOOGLE_SHEET_NAME` (`Gastos`) y `GOOGLE_SERVICE_ACCOUNT` (el JSON completo, que el workflow escribe en `service_account.json`).
- Para ejecutarlo a mano: pestaña Actions → "Seguidor de pagos diario" → Run workflow. `gh` no está instalado en WSL.
- Ya no se usan la tarea de Windows (se eliminó) ni `setup_cron.sh`: WSL se apaga sin una terminal abierta, así que cron nunca se ejecutaría. `run.sh` sirve para ejecutarlo en local.

## Pendiente

Hay correos del BCP que se ignoran a propósito: transferencias (entre cuentas propias y a terceros), retiros de "wardadito", estados de cuenta y pagos de tarjeta. Falta decidir si se registran las transferencias a terceros y los retiros.
