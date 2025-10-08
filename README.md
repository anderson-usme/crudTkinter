## 🧩 Sistema de Gestión de Clientes

Aplicación de escritorio desarrollada en **Python** con **Tkinter** y **MySQL**, que permite registrar y administrar la información de clientes mediante una interfaz gráfica sencilla.

## 🚀 Características

- **Crear, leer, actualizar y eliminar** registros de clientes  
- Interfaz gráfica con **Tkinter** y **ttk**  
- Conexión a base de datos **MySQL**  
- **Validación de datos** y manejo de errores básico  
- **Tabla interactiva** (Treeview) para visualización de datos

## 🛠️ Tecnologías Utilizadas

- **Python 3.11.5**  
- **Tkinter** (incluido en la instalación estándar de Python)  
- **mysql-connector-python** (MySQL Connector)  
- **ttk** (widgets temáticos para Tkinter)

## 📦 Estructura del Proyecto

```
├── pythonmysql.py    # Archivo principal con la interfaz (Tkinter)
├── clientes.py       # Lógica de negocio para clientes (insertar datos)
├── conexion.py       # Manejo de conexión a la base de datos MySQL
├── requirements.txt  # Dependencias del proyecto
└── README.md         # Este archivo
```

## ⚙️ Instalación y Configuración

1. **Clonar el repositorio**
```bash
git clone https://github.com/tuusuario/gestion-clientes.git
cd gestion-clientes
```

2. **Crear y activar un entorno virtual**
- En Windows:
```bash
python -m venv venv
venv\Scripts\activate
```
- En Linux / macOS:
```bash
python -m venv venv
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar la base de datos MySQL**  
Ejecuta en tu servidor MySQL (por ejemplo via MySQL Workbench o consola):
```sql
CREATE DATABASE clientesdb;
USE clientesdb;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    apellidos VARCHAR(100),
    sexo VARCHAR(20)
);
```

5. **Ajustar conexión (si aplica)**  
Abre `conexion.py` y modifica las credenciales si tu servidor MySQL usa otro **usuario**, **password**, **host** o **port**:
```py
Conexion = mysql.connector.connect(
    user="root",
    password="",
    host="localhost",
    database="clientesdb",
    port="3306"
)
```
> **Importante:** evita dejar contraseñas en repositorios públicos — usa variables de entorno en proyectos reales.

6. **Ejecutar la aplicación**
```bash
python pythonmysql.py
```

## 💡 Uso

1. Abre la aplicación ejecutando `python pythonmysql.py`.  
2. Ingresa **Nombres**, **Apellidos** y selecciona **Sexo**.  
3. Haz clic en **Guardar** para insertar el registro en la tabla `usuarios`.  
4. La tabla en la interfaz (Treeview) muestra los registros; actualmente el proyecto implementa la inserción en BD (`clientes.py`) y la interfaz básica (`pythonmysql.py`).

## 🧠 Estructura de Clases / Archivos

- **`Cconexion`** (en `conexion.py`) → establece la conexión con **MySQL**.  
- **`cclientes`** (en `clientes.py`) → contiene el método **`ingresarClientes`** para insertar registros en la tabla `usuarios`.  
- **`formularioClientes` / formulario()** (en `pythonmysql.py`) → define la interfaz gráfica con los widgets, botones y el Treeview.

## 🧾 requirements.txt

Contenido sugerido (archivo `requirements.txt`):
```
mysql-connector-python
```
> **Nota:** **Tkinter** forma parte de la instalación estándar de Python y no se instala con `pip`.

## 🛠️ Sugerencias de Mejora

- Implementar la carga de registros desde la BD al iniciar la interfaz (llenar el Treeview).  
- Añadir funciones de **Modificar** y **Eliminar** conectadas a la BD.  
- Añadir validaciones más robustas y manejo de excepciones para la conexión y consultas.  
- Usar variables de entorno para las credenciales de la base de datos (evitar hardcodear contraseñas).

## 👨‍💻 Autor

**Anderson Usme** — desarrollador junior con gran capacidad de aprendizaje y adaptación.
