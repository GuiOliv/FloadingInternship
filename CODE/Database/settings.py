import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASES = {
    "default": {
        "ENGINE": "mssql",
        "NAME": "Clientportal",
        "USER": os.getenv("DB_USER"),
        "PASSWORD": os.getenv("DB_PASSWORD"),
        "HOST": "Floading.database.windows.net",
        "PORT": "1433"
    }
}

INSTALLED_APPS = ("Database.db",)