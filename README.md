# Urbanizacion Piemonte

Aplicacion web de gestion de la Urbanizacion Piemonte desarrollada con Django.

## Instalacion

1. Crea y activa un entorno virtual de Python.
2. Instala las dependencias:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Configura las variables locales necesarias en `.env`.
4. Inicia el servidor de desarrollo:

   ```powershell
   python manage.py runserver
   ```

Los archivos de configuracion privada, bases de datos locales, respaldos, exportaciones y archivos subidos no forman parte del repositorio.

## Copias de seguridad en Railway

1. Monta un Volume persistente en el servicio web `urbanizacion`, por ejemplo en `/data`. Railway proporciona `RAILWAY_VOLUME_MOUNT_PATH`; las copias se guardan en `copia de seguridad Piemonte` dentro de ese volumen. Sin un Volume, la aplicación rechaza crear copias para evitar respaldos efímeros.
2. Configura la variable secreta `PIEMONTE_BACKUP_CRON_TOKEN` en el servicio web y en un servicio Cron separado. No la guardes en el repositorio ni la incluyas en el comando.
3. En el Cron, programa `*/5 * * * *` (horario UTC; Railway requiere intervalos de al menos cinco minutos) y usa este comando de inicio para invocar la aplicación web:

   ```sh
   python -c "import os,urllib.request; req=urllib.request.Request('https://urbanizacion-production.up.railway.app/internal/copias-seguridad/run/',data=b'',method='POST',headers={'Authorization':'Bearer '+os.environ['PIEMONTE_BACKUP_CRON_TOKEN']}); print(urllib.request.urlopen(req,timeout=300).read().decode())"
   ```

   El Cron solo invoca el endpoint autenticado; no necesita un Volume ni acceso directo a la base de datos. La aplicación web decide si la frecuencia configurada requiere crear las copias.
4. La copia de información MySQL es JSONL y contiene solo registros de base de datos. El ZIP de proyecto incluye el código y una exportación de la base de datos; ambos archivos quedan en el mismo Volume.
