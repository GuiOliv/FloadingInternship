from datetime import date
from django.db.models.query import QuerySet
from Database.db.models import Sessions

def GetSessions(start_date: date, end_date: date = date.today(), columns = None) -> QuerySet:
    if columns:
        return Sessions.objects.filter(endtime__gte = start_date, endtime__lte = end_date, status__exact = "COMPLETED").values(*columns)
    
    return Sessions.objects.filter(endtime__gte = start_date, endtime__lte = end_date, status__exact = "COMPLETED")

def GetSessionsByOU(ou: str, start_date: date, end_date: date, columns = None) -> QuerySet:
    if columns:
        return Sessions.objects.filter(ou__startswith = ou, endtime__gte = start_date, endtime__lte = end_date, status__exact = "COMPLETED").values(*columns)
    
    return Sessions.objects.filter(ou__startswith = ou, endtime__gte = start_date, endtime__lte = end_date, status__exact = "COMPLETED")

def GetColumnNames() -> list[str]:
    return [field.name for field in Sessions._meta.get_fields()]