# Planning - Sistema de Captura de Pagos

## Información del Proyecto

### 1. Fuentes de Datos
**¿De dónde vienen los correos con pagos?**
- Banco/Yape: [ X] Sí, [ ] No
- Palabras clave a buscar: 
  - YAPE
  - BCP
  - Identifica otra en base a los ejemplos, mira el correo q manda las notificaciones 

**Ejemplo de correo (asunto y contenido):**
```
BCP Notificaciones <notificaciones@notificacionesbcp.com.pe>
    Constancia de recepción de Yapeo a celular BCP - Servicio de Notificaciones BCP
      Recibidos

      BCP Notificaciones <notificaciones@notificacionesbcp.com.pe>
      0:25 (hace 20 horas)
      para mí


      
      Hola Elvis Alfred,

      Recibiste un yapeo de S/ 79.00 de Phocco Caceres Gruzver Romario.

      Por tu seguridad te enviamos los datos de tu yapeo.

      
      Monto

      
      Monto recibido	S/ 79.00
      
      Datos de la operación

      
      Operación realizada	Yapeo a celular
      Fecha y hora	24 de septiembre de 2026 - 12:25 AM
      Enviado por	Phocco Caceres Gruzver Romario

  - TARJETA
      Realizaste un consumo con tu Tarjeta de Crédito BCP - Servicio de Notificaciones BCP
      Recibidos

      BCP Notificaciones <notificaciones@notificacionesbcp.com.pe>
      18:52 (hace 1 hora)
      para mí


      
      Hola Elvis Alfred,

      Realizaste un consumo de S/ 179.00 con tu Tarjeta de Crédito BCP en VM*NEOVISION.

      Por tu seguridad, te enviamos los datos de tu operación.

      
      Monto

      
      Total del consumo	S/ 179.00
      
      Datos de la operación

      
      Operación realizada	Consumo Tarjeta de Crédito
      Fecha y hora	24 de setiembre de 2026 - 06:52 PM
      Número de Tarjeta de Crédito	************1589
      Empresa	VM*NEOVISION
      Número de operación	0000810480

```

### 2. Estructura de Datos
**Columnas en Google Sheets:**
- [X] Fecha
- [X] Monto
- [X] Tipo (Yape/Tarjeta/Otro)
- [X] Concepto
- [X] Categoría
- Otras:

### 3. Categorías
**¿Cómo categorizar los pagos?**
- Ingresos / Egresos
- Por concepto (Venta, Servicios, etc)
- Por persona
- Otra: 

**Ejemplos:**
- Pago por "venta de X" → Categoría: "Ventas"
- Pago de "servicio de Y" → Categoría: "Servicios"

### 4. Automatización
- Ejecución: [ ] Manual [X] Diaria [ ] Semanal
- Evitar duplicados: [ ] Sí [X] No
- Link Google Sheet: https://docs.google.com/spreadsheets/d/1JaOAFHGb1nWzQWd4_VneRmkoFE1TkJt_wO5Z9H4w9o8/edit?usp=sharing

### 5. Notas Adicionales
