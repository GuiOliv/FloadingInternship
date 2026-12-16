from datetime import date
from functools import reduce
from django.db.models.query import QuerySet, RawQuerySet
from django.db.models import Q
from Database.db.models import Energymetervalues, Organizationalunits, Energymeters
import operator

def GetMeterValues(ou :str, start_date : date, end_date : date = date.today(), columns = None) -> QuerySet:
    gateways = GetGateways(ou)

    energyMeters = GetEnergyMeters(gateways)
    if not energyMeters:
        raise Exception(f"{ou} doesn't have any energy meters")
    
    if columns:
        return Energymetervalues.objects.filter(reduce(operator.or_, (Q(energymeterid=x) for x in energyMeters))).filter(timestamp__gte = start_date, timestamp__lte = end_date).values(*columns)
    return Energymetervalues.objects.filter(reduce(operator.or_, (Q(energymeterid=x) for x in energyMeters))).filter(timestamp__gte = start_date, timestamp__lte = end_date)
            

def GetGateways(ou : str) -> list[str]:
    return [x for x in list(Organizationalunits.objects.filter(code__startswith = ou).values_list('energymetergatewayid', flat=True)) if x]

def GetEnergyMeters(gateways : list[str]) -> list[str]:
    return Energymeters.objects.filter(reduce(operator.or_, (Q(gatewayid=x) for x in gateways)), ).values_list('energymeterid', flat=True)

def GetColumnNames() -> list[str]:
    return [field.name for field in Energymetervalues._meta.get_fields()]

def GetEnergyMeterValues(ou :str, start_date : date, end_date : date = date.today(), columns = None) -> RawQuerySet:
    if columns:
        return Energymetervalues.objects.raw("""SELECT {0} FROM energyMeterValues
                                                INNER JOIN energyMeters ON energyMeters.energyMeterID = energyMeterValues.energyMeterID
                                                INNER JOIN organizationalUnits ON energyMeters.gatewayID = organizationalUnits.energymeterGatewayID
                                                WHERE code LIKE '%%{1}%%' AND timestamp >= '{2}' AND timestamp <= '{3}'
                                                """.format(','.join(columns), ou, start_date, end_date)
                                            )
    
    return Energymetervalues.objects.raw("""SELECT * FROM energyMeterValues
                                                INNER JOIN energyMeters ON energyMeters.energyMeterID = energyMeterValues.energyMeterID
                                                INNER JOIN organizationalUnits ON energyMeters.gatewayID = organizationalUnits.energymeterGatewayID
                                                WHERE code LIKE '%%{0}%%' AND timestamp >= '{1}' AND timestamp <= '{2}'
                                                """.format(ou, start_date, end_date)
                                            )