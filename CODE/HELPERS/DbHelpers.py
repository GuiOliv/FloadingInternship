from pandas import DataFrame
from django.db.models.query import QuerySet

def ConnectDb():
    import django
    import os
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Database.settings')
    os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
    django.setup()

class to_df:
    def __rmatmul__(self, q : QuerySet) -> DataFrame:
        return DataFrame(list(q.values()))