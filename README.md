## Acortador de URLs

Un acortador de URLs sencillo construido con Flask y SQLAlchemy. Permite convertir URLs largas en enlaces cortos únicos, con conteo de clics.

# Características

Genera códigos cortos aleatorios y únicos para cualquier URL

Redirección automática del código corto a la URL original

Contador de clics por enlace

Base de datos SQLite (fácil de migrar a PostgreSQL/MySQL)

# Tecnologías

**Python 3**

**Flask**

**Flask-SQLAlchemy**

**SQLite**

# Instalación
Clona el repositorio:

bash

git clone https://github.com/tu-usuario/url-shortener.git

cd url-shortener

Crea un entorno virtual e instálalo:

bash

python -m venv venv

source venv/bin/activate  # En Windows: venv\Scripts\activate

pip install -r requirements.txt

Ejecuta la aplicación:

bash

python app.py

Abre tu navegador en http://127.0.0.1:5000



# Estructura del proyecto


url_shortener/

├── app.py              # Lógica principal y rutas de Flask

├── models.py            # Modelo de la base de datos

├── templates/

│   └── index.html       # Formulario e interfaz de usuario

├── requirements.txt

├── shortener.db          # Base de datos (se genera automáticamente)

└── README.md


# Uso

Pega la URL larga que quieres acortar en el formulario de la página principal.

Haz clic en "Acortar".

Copia el enlace corto generado y compártelo.

Al visitar el enlace corto, serás redirigido automáticamente a la URL original.

## Despliegue

Este proyecto está desplegado en Render:
https://url-shortener-k1jl.onrender.com/

### Desplegar tu propia copia
1. Haz fork de este repositorio
2. Crea una cuenta en [Render](https://render.com)
3. Conecta tu repo y configura:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

# Rutas disponibles

Ruta	Método	Descripción

/	GET, POST	Formulario para crear un nuevo enlace corto

/<codigo>	GET	Redirige al usuario a la URL original

## Nota técnica

Este proyecto usa SQLite como base de datos, lo cual es ideal para desarrollo 
local y demos pequeñas. Sin embargo, en el plan gratuito de Render el sistema 
de archivos es efímero: cada vez que el servicio se "duerme" por inactividad 
y vuelve a despertar, la base de datos se reinicia y los enlaces guardados 
se pierden.

Para un entorno de producción real, lo recomendable sería migrar a una base 
de datos persistente como PostgreSQL (Render ofrece una instancia gratuita). 
Se deja como una posible mejora futura del proyecto.


# Licencia

Este proyecto está bajo la licencia MIT. Puedes usarlo y modificarlo libremente.

# Autor

Hecho con Python y Flask por Pablo Jiménez Macías.