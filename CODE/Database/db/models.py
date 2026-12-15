# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Apikeyorganizationalunit(models.Model):
    pk = models.CompositePrimaryKey('ApiKeysId', 'OrganizationalUnitsId')
    apikeysid = models.ForeignKey('Apikeys', models.DB_CASCADE, db_column='ApiKeysId')  # Field name made lowercase.
    organizationalunitsid = models.ForeignKey('Organizationalunits', models.DB_CASCADE, db_column='OrganizationalUnitsId')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ApiKeyOrganizationalUnit'


class Apikeys(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    prefix = models.CharField(db_column='Prefix', max_length=450)  # Field name made lowercase.
    keyhash = models.CharField(db_column='KeyHash', unique=True, max_length=450)  # Field name made lowercase.
    name = models.TextField(db_column='Name')  # Field name made lowercase.
    ownerid = models.TextField(db_column='OwnerId')  # Field name made lowercase.
    scopes = models.TextField(db_column='Scopes')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    expiresat = models.DateTimeField(db_column='ExpiresAt', blank=True, null=True)  # Field name made lowercase.
    revokedat = models.DateTimeField(db_column='RevokedAt', blank=True, null=True)  # Field name made lowercase.
    lastusedat = models.DateTimeField(db_column='LastUsedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ApiKeys'


class Attachments(models.Model):
    maintenanceid = models.ForeignKey('Maintenances', models.DO_NOTHING, db_column='maintenanceID', blank=True, null=True)  # Field name made lowercase.
    ticketid = models.ForeignKey('Tickets', models.DO_NOTHING, db_column='ticketID', blank=True, null=True)  # Field name made lowercase.
    taskid = models.ForeignKey('Maintenancetasks', models.DO_NOTHING, db_column='taskID', blank=True, null=True)  # Field name made lowercase.
    fileurl = models.TextField(db_column='fileURL', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(blank=True, null=True)
    uploaddate = models.DateField(db_column='uploadDate', blank=True, null=True)  # Field name made lowercase.
    fieldkey = models.TextField(db_column='fieldKey', blank=True, null=True)  # Field name made lowercase.
    capturedat = models.DateTimeField(db_column='CapturedAt', blank=True, null=True)  # Field name made lowercase.
    contenttype = models.CharField(db_column='ContentType', max_length=100, blank=True, null=True)  # Field name made lowercase.
    deletedat = models.DateTimeField(db_column='DeletedAt', blank=True, null=True)  # Field name made lowercase.
    devicemodel = models.CharField(db_column='DeviceModel', max_length=255, blank=True, null=True)  # Field name made lowercase.
    drivefileid = models.CharField(db_column='DriveFileId', max_length=100, blank=True, null=True)  # Field name made lowercase.
    filesize = models.BigIntegerField(db_column='FileSize', blank=True, null=True)  # Field name made lowercase.
    gpslat = models.FloatField(db_column='GpsLat', blank=True, null=True)  # Field name made lowercase.
    gpslon = models.FloatField(db_column='GpsLon', blank=True, null=True)  # Field name made lowercase.
    sha256 = models.CharField(db_column='Sha256', max_length=64, blank=True, null=True)  # Field name made lowercase.
    storageprovider = models.CharField(db_column='StorageProvider', max_length=20, blank=True, null=True)  # Field name made lowercase.
    uploadedat = models.DateTimeField(db_column='UploadedAt', blank=True, null=True)  # Field name made lowercase.
    uploadedby = models.CharField(db_column='UploadedBy', max_length=255, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attachments'


class Batteries(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=450)  # Field name made lowercase.
    name = models.TextField(db_column='Name', blank=True, null=True)  # Field name made lowercase.
    capacitykwh = models.FloatField(db_column='CapacityKWh', blank=True, null=True)  # Field name made lowercase.
    ou = models.CharField(db_column='Ou', max_length=255, blank=True, null=True)  # Field name made lowercase.
    installationdate = models.DateField(db_column='InstallationDate', blank=True, null=True)  # Field name made lowercase.
    lastinspection = models.DateField(db_column='LastInspection', blank=True, null=True)  # Field name made lowercase.
    locationid = models.ForeignKey('Cdrlocation', models.DO_NOTHING, db_column='LocationId', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Batteries'


class Batterymetervalues(models.Model):
    batteryid = models.CharField(db_column='BatteryId', max_length=450)  # Field name made lowercase.
    timestamp = models.DateTimeField(db_column='Timestamp')  # Field name made lowercase.
    soc = models.FloatField(db_column='SOC', blank=True, null=True)  # Field name made lowercase.
    energystored = models.FloatField(db_column='EnergyStored', blank=True, null=True)  # Field name made lowercase.
    tempavg = models.FloatField(db_column='TempAvg', blank=True, null=True)  # Field name made lowercase.
    totalenergycharged = models.FloatField(db_column='TotalEnergyCharged', blank=True, null=True)  # Field name made lowercase.
    totalenergydischarged = models.FloatField(db_column='TotalEnergyDischarged', blank=True, null=True)  # Field name made lowercase.
    power = models.FloatField(db_column='Power', blank=True, null=True)  # Field name made lowercase.
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'BatteryMeterValues'


class Cachedflexibleaggregate(models.Model):
    organisation_unit_code = models.TextField()
    resolution = models.TextField()
    aggregated_data = models.TextField()
    total_energy = models.FloatField()
    last_updated = models.DateTimeField()
    date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'CachedFlexibleAggregate'


class Chargepointlocation(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.TextField()
    organizationalunitcode = models.TextField(db_column='OrganizationalUnitCode', blank=True, null=True)  # Field name made lowercase.
    exactid = models.TextField(db_column='exactID')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='createdAt')  # Field name made lowercase.
    modifiedat = models.DateTimeField(db_column='modifiedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ChargepointLocation'


class Chargers(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    locationid = models.TextField(db_column='LocationId', blank=True, null=True)  # Field name made lowercase.
    installationdate = models.DateField(db_column='InstallationDate', blank=True, null=True)  # Field name made lowercase.
    lastinspection = models.DateField(db_column='LastInspection', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', blank=True, null=True)  # Field name made lowercase.
    chargepointid = models.TextField(db_column='ChargepointID')  # Field name made lowercase.
    cdrlocationid = models.ForeignKey('Cdrlocation', models.DO_NOTHING, db_column='CdrlocationId', blank=True, null=True)  # Field name made lowercase.
    backoffice = models.TextField(db_column='BackOffice', blank=True, null=True)  # Field name made lowercase.
    ethernetconnectiontype = models.TextField(db_column='EthernetConnectionType', blank=True, null=True)  # Field name made lowercase.
    loadmanagement = models.TextField(db_column='LoadManagement', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Chargers'


class Customers(models.Model):
    companyname = models.TextField(db_column='companyName', blank=True, null=True)  # Field name made lowercase.
    contactperson = models.TextField(db_column='contactPerson', blank=True, null=True)  # Field name made lowercase.
    email = models.TextField(blank=True, null=True)
    phonenumber = models.TextField(db_column='phoneNumber', blank=True, null=True)  # Field name made lowercase.
    locationid = models.IntegerField(db_column='locationID', blank=True, null=True)  # Field name made lowercase.
    invoicedetails = models.TextField(db_column='invoiceDetails', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Customers'


class Drivefolders(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    entitytype = models.CharField(db_column='EntityType', max_length=30)  # Field name made lowercase.
    entityid = models.CharField(db_column='EntityId', max_length=255)  # Field name made lowercase.
    rootfolderid = models.CharField(db_column='RootFolderId', max_length=100)  # Field name made lowercase.
    drivefolderid = models.CharField(db_column='DriveFolderId', max_length=100)  # Field name made lowercase.
    parentdrivefolderid = models.CharField(db_column='ParentDriveFolderId', max_length=100, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=500)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DriveFolders'
        unique_together = (('entitytype', 'entityid', 'rootfolderid'),)


class Globalsettingsmaintenance(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    preferredinspectorid = models.TextField(db_column='PreferredInspectorId', blank=True, null=True)  # Field name made lowercase.
    preferredmaintenancetemplatedcid = models.ForeignKey('Maintenancetemplates', models.DO_NOTHING, db_column='PreferredMaintenanceTemplateDCId', blank=True, null=True)  # Field name made lowercase.
    preferredmaintenancetemplateacid = models.ForeignKey('Maintenancetemplates', models.DO_NOTHING, db_column='PreferredMaintenanceTemplateACId', related_name='globalsettingsmaintenance_preferredmaintenancetemplateacid_set', blank=True, null=True)  # Field name made lowercase.
    preferredmaintenancetemplatebatteryid = models.ForeignKey('Maintenancetemplates', models.DO_NOTHING, db_column='PreferredMaintenanceTemplateBatteryId', related_name='globalsettingsmaintenance_preferredmaintenancetemplatebatteryid_set', blank=True, null=True)  # Field name made lowercase.
    jsontags = models.TextField(db_column='JSONTags', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'GlobalSettingsMaintenance'


class Incidents(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    name = models.TextField(db_column='Name')  # Field name made lowercase.
    type = models.TextField(db_column='Type')  # Field name made lowercase.
    starttime = models.DateTimeField(db_column='StartTime')  # Field name made lowercase.
    endtime = models.DateTimeField(db_column='EndTime', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Incidents'


class Invoice(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    invoiceid = models.TextField(db_column='invoiceID')  # Field name made lowercase.
    exactinvoiceid = models.TextField(db_column='exactInvoiceID')  # Field name made lowercase.
    organizationalunitcode = models.TextField(db_column='organizationalUnitCode')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='createdAt')  # Field name made lowercase.
    modifiedat = models.DateTimeField(db_column='modifiedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Invoice'


class Locationsmaintenance(models.Model):
    customerid = models.ForeignKey(Customers, models.DO_NOTHING, db_column='customerID', blank=True, null=True)  # Field name made lowercase.
    address = models.TextField(blank=True, null=True)
    gps_lat = models.FloatField(db_column='GPS_Lat', blank=True, null=True)  # Field name made lowercase.
    gps_lon = models.FloatField(db_column='GPS_Lon', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'LocationsMaintenance'


class Logs(models.Model):
    timestamp = models.DateTimeField(blank=True, null=True)
    source = models.TextField(blank=True, null=True)
    error = models.BooleanField(blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    chargepointid = models.TextField(db_column='chargepointID', blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Logs'


class Msp(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.TextField()
    identifier = models.TextField()
    exactid = models.TextField(db_column='exactID')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='createdAt')  # Field name made lowercase.
    modifiedat = models.DateTimeField(db_column='modifiedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MSP'


class Maintenancetaskmaintenancetemplate(models.Model):
    maintenancetemplateid = models.ForeignKey('Maintenancetemplates', models.DB_CASCADE, db_column='MaintenanceTemplateId', blank=True, null=True)  # Field name made lowercase.
    tasksid = models.ForeignKey('Maintenancetasks', models.DB_SET_NULL, db_column='TasksId', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MaintenanceTaskMaintenanceTemplate'


class Maintenancetasks(models.Model):
    maintenanceid = models.IntegerField(db_column='MaintenanceId', blank=True, null=True)  # Field name made lowercase.
    category = models.TextField(blank=True, null=True)
    component = models.TextField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    note = models.TextField(blank=True, null=True)
    ticketid = models.ForeignKey('Tickets', models.DO_NOTHING, db_column='TicketID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title')  # Field name made lowercase.
    special = models.BooleanField(db_column='Special')  # Field name made lowercase.
    discriminator = models.CharField(db_column='Discriminator', max_length=21)  # Field name made lowercase.
    lastmetervalues = models.TextField(db_column='LastMeterValues', blank=True, null=True)  # Field name made lowercase.
    order = models.IntegerField(db_column='Order', blank=True, null=True)  # Field name made lowercase.
    fieldvalues = models.TextField(db_column='fieldValues')  # Field name made lowercase.
    fields = models.TextField()
    notapplicablereason = models.TextField(db_column='notApplicableReason', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MaintenanceTasks'


class Maintenancetemplates(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    name = models.TextField(db_column='Name')  # Field name made lowercase.
    description = models.TextField(db_column='Description', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MaintenanceTemplates'


class Maintenances(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    chargerid = models.ForeignKey('Chargepoint', models.DO_NOTHING, db_column='chargerID', blank=True, null=True)  # Field name made lowercase.
    dateinspection = models.DateField(db_column='DateInspection', blank=True, null=True)  # Field name made lowercase.
    inspectorname = models.TextField(db_column='InspectorName', blank=True, null=True)  # Field name made lowercase.
    reportpdflink = models.TextField(db_column='ReportPdflink', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', blank=True, null=True)  # Field name made lowercase.
    comments = models.TextField(db_column='Comments', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Maintenances'


class Paymentsession(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    sessionid = models.CharField(db_column='sessionID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    chargepointid = models.CharField(db_column='chargePointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    connectorid = models.IntegerField(db_column='connectorID', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(max_length=255, blank=True, null=True)
    lastupdate = models.DateTimeField(db_column='lastUpdate', blank=True, null=True)  # Field name made lowercase.
    selectedamount = models.FloatField(db_column='selectedAmount', blank=True, null=True)  # Field name made lowercase.
    checkoutid = models.CharField(db_column='checkoutID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    transactionid = models.CharField(db_column='transactionID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    token = models.CharField(max_length=255, blank=True, null=True)
    expiredate = models.DateTimeField(db_column='expireDate', blank=True, null=True)  # Field name made lowercase.
    selectedenergy = models.FloatField(db_column='selectedEnergy', blank=True, null=True)  # Field name made lowercase.
    vat = models.IntegerField()
    transactioncost = models.FloatField(db_column='transactionCost', blank=True, null=True)  # Field name made lowercase.
    paymentstatus = models.CharField(db_column='paymentStatus', max_length=255, blank=True, null=True)  # Field name made lowercase.
    paymentlastfour = models.CharField(db_column='paymentLastFour', max_length=4, blank=True, null=True)  # Field name made lowercase.
    paymentmethod = models.CharField(db_column='paymentMethod', max_length=15, blank=True, null=True)  # Field name made lowercase.
    paymenttime = models.DateTimeField(db_column='paymentTime', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PaymentSession'


class Percentageenergydistribution(models.Model):
    pk = models.CompositePrimaryKey('year', 'percentage')
    year = models.IntegerField()
    percentage = models.FloatField()

    class Meta:
        managed = False
        db_table = 'PercentageEnergyDistribution'


class Portalinvites(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    email = models.CharField(max_length=255)
    ou_id = models.CharField(max_length=100)
    display_name = models.CharField(max_length=255, blank=True, null=True)
    role = models.CharField(max_length=10)
    status = models.CharField(max_length=10)
    invited_by = models.CharField(max_length=255, blank=True, null=True)
    sent_at = models.DateTimeField()
    expires_at = models.DateTimeField()
    accepted_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'PortalInvites'
        unique_together = (('email', 'ou_id'),)


class Portalusers(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    b2c_object_id = models.CharField(max_length=100)
    ou_id = models.CharField(max_length=50)
    email = models.CharField(max_length=255)
    display_name = models.CharField(max_length=255, blank=True, null=True)
    role = models.CharField(max_length=10)
    status = models.CharField(max_length=10)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'PortalUsers'
        unique_together = (('b2c_object_id', 'ou_id'),)


class Sitemessages(models.Model):
    key = models.CharField(db_column='Key', max_length=36)  # Field name made lowercase.
    markdown = models.TextField(db_column='Markdown')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.
    updatedby = models.CharField(db_column='UpdatedBy', max_length=256, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SiteMessages'


class Smartchargingchargers(models.Model):
    chargerid = models.CharField(db_column='ChargerID', primary_key=True, max_length=450)  # Field name made lowercase.
    oucode = models.ForeignKey('Smartchargingconfigs', models.DO_NOTHING, db_column='OuCode')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='IsActive')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingChargers'


class Smartchargingconfigs(models.Model):
    ou = models.CharField(db_column='Ou', primary_key=True, max_length=450)  # Field name made lowercase.
    energyprovider = models.CharField(db_column='EnergyProvider', max_length=50)  # Field name made lowercase.
    providerapikey = models.TextField(db_column='ProviderApiKey', blank=True, null=True)  # Field name made lowercase.
    pricemarkupctperkwh = models.FloatField(db_column='PriceMarkupCtPerKwh')  # Field name made lowercase.
    minchargepowerkw = models.FloatField(db_column='MinChargePowerKw')  # Field name made lowercase.
    maxlocationpowerkw = models.FloatField(db_column='MaxLocationPowerKw', blank=True, null=True)  # Field name made lowercase.
    notificationemail = models.TextField(db_column='NotificationEmail', blank=True, null=True)  # Field name made lowercase.
    smartchargingactive = models.BooleanField(db_column='SmartChargingActive')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.
    averagechargingspace = models.IntegerField(db_column='AverageChargingSpace', blank=True, null=True)  # Field name made lowercase.
    solarchargingactive = models.BooleanField(db_column='SolarChargingActive')  # Field name made lowercase.
    chargeoutsidetimeframe = models.BooleanField(db_column='ChargeOutsideTimeframe')  # Field name made lowercase.
    usechargerschedule = models.BooleanField(db_column='UseChargerSchedule')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingConfigs'


class Smartchargingscheduledates(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    tokenuid = models.CharField(db_column='TokenUID', max_length=450)  # Field name made lowercase.
    oucode = models.CharField(db_column='OuCode', max_length=450)  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    readybytime = models.TimeField(db_column='ReadyByTime')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.
    startbytime = models.TimeField(db_column='StartByTime')  # Field name made lowercase.
    startdayoffset = models.IntegerField(db_column='StartDayOffset')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingScheduleDates'


class Smartchargingscheduledateschargers(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    chargerid = models.ForeignKey(Smartchargingchargers, models.DO_NOTHING, db_column='ChargerID')  # Field name made lowercase.
    oucode = models.ForeignKey(Smartchargingconfigs, models.DO_NOTHING, db_column='OuCode')  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    startbytime = models.TimeField(db_column='StartByTime')  # Field name made lowercase.
    readybytime = models.TimeField(db_column='ReadyByTime')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.
    startdayoffset = models.IntegerField(db_column='StartDayOffset')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingScheduleDatesChargers'


class Smartchargingschedulerecurring(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    tokenuid = models.CharField(db_column='TokenUID', max_length=450)  # Field name made lowercase.
    oucode = models.TextField(db_column='OuCode')  # Field name made lowercase.
    dayofweek = models.IntegerField(db_column='DayOfWeek')  # Field name made lowercase.
    readybytime = models.TimeField(db_column='ReadyByTime')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='IsActive')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    startbytime = models.TimeField(db_column='StartByTime')  # Field name made lowercase.
    startdayoffset = models.IntegerField(db_column='StartDayOffset')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingScheduleRecurring'


class Smartchargingschedulerecurringchargers(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    chargerid = models.ForeignKey(Smartchargingchargers, models.DO_NOTHING, db_column='ChargerID')  # Field name made lowercase.
    oucode = models.ForeignKey(Smartchargingconfigs, models.DB_CASCADE, db_column='OuCode')  # Field name made lowercase.
    dayofweek = models.IntegerField(db_column='DayOfWeek')  # Field name made lowercase.
    startbytime = models.TimeField(db_column='StartByTime')  # Field name made lowercase.
    readybytime = models.TimeField(db_column='ReadyByTime')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='IsActive')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    startdayoffset = models.IntegerField(db_column='StartDayOffset')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingScheduleRecurringChargers'


class Smartchargingsessions(models.Model):
    ocppsessionid = models.CharField(db_column='OcppSessionID', max_length=450)  # Field name made lowercase.
    tokenuid = models.CharField(db_column='TokenUID', max_length=450)  # Field name made lowercase.
    oucode = models.CharField(db_column='OuCode', max_length=450)  # Field name made lowercase.
    chargerid = models.TextField(db_column='ChargerId', blank=True, null=True)  # Field name made lowercase.
    isaccharger = models.BooleanField(db_column='IsAcCharger')  # Field name made lowercase.
    socatstart = models.FloatField(db_column='SocAtStart', blank=True, null=True)  # Field name made lowercase.
    batterycapacitykwh = models.FloatField(db_column='BatteryCapacityKwh', blank=True, null=True)  # Field name made lowercase.
    readybytime = models.TimeField(db_column='ReadyByTime', blank=True, null=True)  # Field name made lowercase.
    energypricessnapshot = models.TextField(db_column='EnergyPricesSnapshot', blank=True, null=True)  # Field name made lowercase.
    calculatedprofile = models.TextField(db_column='CalculatedProfile', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    fallbackused = models.BooleanField(db_column='FallbackUsed')  # Field name made lowercase.
    defaultcapacityused = models.BooleanField(db_column='DefaultCapacityUsed')  # Field name made lowercase.
    notificationsent = models.BooleanField(db_column='NotificationSent')  # Field name made lowercase.
    sessionstartedat = models.DateTimeField(db_column='SessionStartedAt', blank=True, null=True)  # Field name made lowercase.
    sessionendedat = models.DateTimeField(db_column='SessionEndedAt', blank=True, null=True)  # Field name made lowercase.
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    isdualcharging = models.BooleanField(db_column='IsDualCharging')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingSessions'


class Smartchargingtokens(models.Model):
    tokenuid = models.CharField(db_column='TokenUID', primary_key=True, max_length=450)  # Field name made lowercase.
    oucode = models.ForeignKey(Smartchargingconfigs, models.DB_CASCADE, db_column='OuCode')  # Field name made lowercase.
    name = models.TextField(db_column='Name', blank=True, null=True)  # Field name made lowercase.
    isvalid = models.BooleanField(db_column='IsValid', blank=True, null=True)  # Field name made lowercase.
    batterycapacitykwh = models.FloatField(db_column='BatteryCapacityKwh', blank=True, null=True)  # Field name made lowercase.
    maxchargepowerkwk = models.FloatField(db_column='MaxChargePowerKwk', blank=True, null=True)  # Field name made lowercase.
    smartchargingenabled = models.BooleanField(db_column='SmartChargingEnabled')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='IsActive')  # Field name made lowercase.
    lastsyncedat = models.DateTimeField(db_column='LastSyncedAt', blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SmartChargingTokens'


class Solararrays(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    solarlocationid = models.ForeignKey('Solarlocations', models.DO_NOTHING, db_column='SolarLocationId')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=200)  # Field name made lowercase.
    tilt = models.FloatField(db_column='Tilt')  # Field name made lowercase.
    azimuth = models.FloatField(db_column='Azimuth')  # Field name made lowercase.
    panelcount = models.IntegerField(db_column='PanelCount', blank=True, null=True)  # Field name made lowercase.
    panelwp = models.FloatField(db_column='PanelWp', blank=True, null=True)  # Field name made lowercase.
    kwp = models.FloatField(db_column='Kwp')  # Field name made lowercase.
    invertermaxkw = models.FloatField(db_column='InverterMaxKw')  # Field name made lowercase.
    systemlossfactor = models.FloatField(db_column='SystemLossFactor')  # Field name made lowercase.
    solarmeterid = models.TextField(db_column='SolarMeterId', blank=True, null=True)  # Field name made lowercase.
    calibrationfactor = models.FloatField(db_column='CalibrationFactor')  # Field name made lowercase.
    active = models.BooleanField(db_column='Active')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SolarArrays'


class Solarcalibrationhistories(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    solararrayid = models.ForeignKey(Solararrays, models.DB_CASCADE, db_column='SolarArrayId')  # Field name made lowercase.
    calculatedat = models.DateTimeField(db_column='CalculatedAt')  # Field name made lowercase.
    periodstart = models.DateTimeField(db_column='PeriodStart')  # Field name made lowercase.
    periodend = models.DateTimeField(db_column='PeriodEnd')  # Field name made lowercase.
    daysused = models.IntegerField(db_column='DaysUsed')  # Field name made lowercase.
    actualkwh = models.FloatField(db_column='ActualKwh')  # Field name made lowercase.
    forecastkwh = models.FloatField(db_column='ForecastKwh')  # Field name made lowercase.
    factor = models.FloatField(db_column='Factor')  # Field name made lowercase.
    applied = models.BooleanField(db_column='Applied')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SolarCalibrationHistories'


class Solarlocations(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    organizationalunitcode = models.CharField(db_column='OrganizationalUnitCode', max_length=100)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=200)  # Field name made lowercase.
    latitude = models.FloatField(db_column='Latitude', blank=True, null=True)  # Field name made lowercase.
    longitude = models.FloatField(db_column='Longitude', blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SolarLocations'


class Solarproductionforecasts(models.Model):
    id = models.BigAutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    solararrayid = models.ForeignKey(Solararrays, models.DB_CASCADE, db_column='SolarArrayId')  # Field name made lowercase.
    weatherfetchrunid = models.ForeignKey('Weatherfetchruns', models.DO_NOTHING, db_column='WeatherFetchRunId')  # Field name made lowercase.
    validtime = models.DateTimeField(db_column='ValidTime')  # Field name made lowercase.
    powerkwraw = models.FloatField(db_column='PowerKwRaw')  # Field name made lowercase.
    powerkw = models.FloatField(db_column='PowerKw')  # Field name made lowercase.
    energykwh = models.FloatField(db_column='EnergyKwh')  # Field name made lowercase.
    calibrationfactorused = models.FloatField(db_column='CalibrationFactorUsed')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SolarProductionForecasts'
        unique_together = (('solararrayid', 'validtime'),)


class Solarweatherforecasts(models.Model):
    id = models.BigAutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    solarlocationid = models.ForeignKey(Solarlocations, models.DB_CASCADE, db_column='SolarLocationId')  # Field name made lowercase.
    weatherfetchrunid = models.ForeignKey('Weatherfetchruns', models.DO_NOTHING, db_column='WeatherFetchRunId')  # Field name made lowercase.
    validtime = models.DateTimeField(db_column='ValidTime')  # Field name made lowercase.
    ghi = models.FloatField(db_column='Ghi')  # Field name made lowercase.
    temperature = models.FloatField(db_column='Temperature')  # Field name made lowercase.
    windspeed = models.FloatField(db_column='WindSpeed', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SolarWeatherForecasts'
        unique_together = (('solarlocationid', 'validtime'),)


class Subscriptions(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    identifier = models.TextField()
    organizationalunitcode = models.TextField(db_column='organizationalUnitCode')  # Field name made lowercase.
    platformfeebackofficepercentage = models.FloatField(db_column='platformFeeBackofficePercentage')  # Field name made lowercase.
    platformfeebackofficeterm = models.TextField(db_column='platformFeeBackofficeTerm')  # Field name made lowercase.
    backofficefeechargerac = models.FloatField(db_column='BackofficeFeeChargerAC')  # Field name made lowercase.
    backofficefeechargeracterm = models.TextField(db_column='BackofficeFeeChargerACTerm')  # Field name made lowercase.
    backofficefeechargerdc = models.FloatField(db_column='BackofficeFeeChargerDC')  # Field name made lowercase.
    backofficefeechargerdcterm = models.TextField(db_column='BackofficeFeeChargerDCTerm')  # Field name made lowercase.
    platformfeepayter = models.FloatField(db_column='platformFeePayter')  # Field name made lowercase.
    platformfeepayterterm = models.TextField(db_column='platformFeePayterterm')  # Field name made lowercase.
    clientportalfee = models.FloatField(db_column='clientportalFee')  # Field name made lowercase.
    clientportalfeeterm = models.TextField(db_column='clientportalFeeTerm')  # Field name made lowercase.
    maintenancefeedccharger = models.FloatField(db_column='maintenanceFeeDCCharger')  # Field name made lowercase.
    maintenancefeedcchargerterm = models.TextField(db_column='maintenanceFeeDCChargerTerm')  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='createdAt')  # Field name made lowercase.
    modifiedat = models.DateTimeField(db_column='modifiedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Subscriptions'


class Tickets(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    deviceid = models.ForeignKey('Chargepoint', models.DO_NOTHING, db_column='DeviceId', blank=True, null=True)  # Field name made lowercase.
    errorcode = models.TextField(db_column='ErrorCode', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', blank=True, null=True)  # Field name made lowercase.
    priority = models.TextField(db_column='Priority', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', blank=True, null=True)  # Field name made lowercase.
    dateinspection = models.DateField(db_column='DateInspection', blank=True, null=True)  # Field name made lowercase.
    inspectorid = models.TextField(db_column='InspectorId', blank=True, null=True)  # Field name made lowercase.
    source = models.TextField(db_column='Source', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title')  # Field name made lowercase.
    category = models.TextField(db_column='Category')  # Field name made lowercase.
    comment = models.TextField(db_column='Comment', blank=True, null=True)  # Field name made lowercase.
    batteryticket_dateinspection = models.DateField(db_column='BatteryTicket_DateInspection', blank=True, null=True)  # Field name made lowercase.
    batteryticket_deviceid = models.ForeignKey(Batteries, models.DO_NOTHING, db_column='BatteryTicket_DeviceId', blank=True, null=True)  # Field name made lowercase.
    discriminator = models.CharField(db_column='Discriminator', max_length=13)  # Field name made lowercase.
    drivefolderid = models.CharField(db_column='DriveFolderId', max_length=100, blank=True, null=True)  # Field name made lowercase.
    reportdrivefileid = models.CharField(db_column='ReportDriveFileId', max_length=100, blank=True, null=True)  # Field name made lowercase.
    reportgeneratedat = models.DateTimeField(db_column='ReportGeneratedAt', blank=True, null=True)  # Field name made lowercase.
    inspectioncity = models.CharField(db_column='InspectionCity', max_length=100, blank=True, null=True)  # Field name made lowercase.
    inspectionhousenumber = models.CharField(db_column='InspectionHouseNumber', max_length=20, blank=True, null=True)  # Field name made lowercase.
    inspectionpostalcode = models.CharField(db_column='InspectionPostalCode', max_length=20, blank=True, null=True)  # Field name made lowercase.
    inspectionstreet = models.CharField(db_column='InspectionStreet', max_length=200, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tickets'


class Tokengroups(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=36)  # Field name made lowercase.
    oucode = models.TextField(db_column='OUCode')  # Field name made lowercase.
    name = models.TextField(db_column='Name')  # Field name made lowercase.
    targetoucodes = models.TextField(db_column='TargetOUCodes', blank=True, null=True)  # Field name made lowercase.
    overridetariffid = models.TextField(db_column='OverrideTariffID', blank=True, null=True)  # Field name made lowercase.
    isprefix = models.BooleanField(db_column='IsPrefix')  # Field name made lowercase.
    targetchargepointids = models.TextField(db_column='TargetChargepointIDs', blank=True, null=True)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    updatedat = models.DateTimeField(db_column='UpdatedAt')  # Field name made lowercase.
    syncedat = models.DateTimeField(db_column='SyncedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TokenGroups'


class Usermaintenancesettings(models.Model):
    userobjectid = models.CharField(db_column='UserObjectId', primary_key=True, max_length=450)  # Field name made lowercase.
    isoptedinformaintenanceemails = models.BooleanField(db_column='IsOptedInForMaintenanceEmails')  # Field name made lowercase.
    jsontags = models.TextField(db_column='JSONTags')  # Field name made lowercase.
    isoptedinforcdremails = models.BooleanField(db_column='IsOptedInForCDREmails')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'UserMaintenanceSettings'


class VolvoPower(models.Model):
    timestamp = models.DateTimeField(blank=True, null=True)
    locatie = models.CharField(max_length=50, blank=True, null=True)
    meter = models.CharField(max_length=50, blank=True, null=True)
    value = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Volvo_Power'


class VolvoChargers(models.Model):
    timestamp = models.DateTimeField(blank=True, null=True)
    location = models.CharField(max_length=50, blank=True, null=True)
    chargepointid = models.CharField(db_column='chargepointID', max_length=50, blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    sessionid = models.CharField(db_column='sessionID', max_length=50, blank=True, null=True)  # Field name made lowercase.
    value = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Volvo_chargers'


class VolvoChargersFiltered(models.Model):
    timestamp = models.DateTimeField(blank=True, null=True)
    chargepointid = models.CharField(db_column='chargepointID', max_length=50, blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    location = models.CharField(max_length=50, blank=True, null=True)
    metervalue = models.FloatField(blank=True, null=True)
    deltavalue = models.FloatField(blank=True, null=True)
    power = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Volvo_chargers_filtered'


class Weatherfetchruns(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    fetchedat = models.DateTimeField(db_column='FetchedAt')  # Field name made lowercase.
    completedat = models.DateTimeField(db_column='CompletedAt', blank=True, null=True)  # Field name made lowercase.
    source = models.CharField(db_column='Source', max_length=50)  # Field name made lowercase.
    model = models.CharField(db_column='Model', max_length=50)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=20)  # Field name made lowercase.
    errormessage = models.TextField(db_column='ErrorMessage', blank=True, null=True)  # Field name made lowercase.
    locationsprocessed = models.IntegerField(db_column='LocationsProcessed', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'WeatherFetchRuns'


class Efmigrationshistory(models.Model):
    migrationid = models.CharField(db_column='MigrationId', primary_key=True, max_length=150)  # Field name made lowercase.
    productversion = models.CharField(db_column='ProductVersion', max_length=32)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = '__EFMigrationsHistory'


class Aichargerincident(models.Model):
    chargepointid = models.CharField(db_column='chargepointId', max_length=50)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    eventtype = models.CharField(db_column='eventType', max_length=20)  # Field name made lowercase.
    problemlabel = models.CharField(db_column='problemLabel', max_length=100, blank=True, null=True)  # Field name made lowercase.
    affectedpercentage = models.DecimalField(db_column='affectedPercentage', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    isresolved = models.BooleanField(db_column='isResolved')  # Field name made lowercase.
    isescalated = models.BooleanField(db_column='isEscalated')  # Field name made lowercase.
    actionstaken = models.TextField(db_column='actionsTaken', blank=True, null=True)  # Field name made lowercase.
    detectedat = models.DateTimeField(db_column='detectedAt')  # Field name made lowercase.
    resolvedat = models.DateTimeField(db_column='resolvedAt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'aiChargerIncident'


class AlembicVersion(models.Model):
    version_num = models.CharField(primary_key=True, max_length=32)

    class Meta:
        managed = False
        db_table = 'alembic_version'


class Authorisationstatus(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    timestamp = models.DateTimeField()
    chargepointid = models.CharField(db_column='chargepointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    idtag = models.CharField(db_column='idTag', max_length=255, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(max_length=255, blank=True, null=True)
    transactionid = models.CharField(db_column='transactionId', max_length=255, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'authorisationstatus'


class Cdrdata(models.Model):
    tenantid = models.TextField(db_column='tenantId', blank=True, null=True)  # Field name made lowercase.
    chargepointid = models.TextField(db_column='chargePointId', blank=True, null=True)  # Field name made lowercase.
    connectorid = models.IntegerField(db_column='connectorId', blank=True, null=True)  # Field name made lowercase.
    cdrlocationid = models.ForeignKey('Cdrlocation', models.DO_NOTHING, db_column='cdrLocationId', blank=True, null=True)  # Field name made lowercase.
    token = models.CharField(max_length=255, blank=True, null=True)
    startedbyinfoid = models.ForeignKey('Startedbyinfo', models.DO_NOTHING, db_column='startedByInfoId', blank=True, null=True)  # Field name made lowercase.
    totalenergyinkwh = models.FloatField(db_column='totalEnergyInKwh', blank=True, null=True)  # Field name made lowercase.
    totaltimeinhours = models.FloatField(db_column='totalTimeInHours', blank=True, null=True)  # Field name made lowercase.
    total_price = models.FloatField(blank=True, null=True)
    priceinfoid = models.ForeignKey('Priceinfo', models.DO_NOTHING, db_column='priceInfoId', blank=True, null=True)  # Field name made lowercase.
    created = models.DateTimeField(blank=True, null=True)
    lastupdated = models.DateTimeField(db_column='lastUpdated', blank=True, null=True)  # Field name made lowercase.
    ou = models.TextField(blank=True, null=True)
    ouid = models.TextField(db_column='ouId', blank=True, null=True)  # Field name made lowercase.
    ouname = models.TextField(db_column='ouName', blank=True, null=True)  # Field name made lowercase.
    tariffid = models.TextField(db_column='tariffId', blank=True, null=True)  # Field name made lowercase.
    tariffname = models.TextField(db_column='tariffName', blank=True, null=True)  # Field name made lowercase.
    starttariff = models.FloatField(db_column='startTariff', blank=True, null=True)  # Field name made lowercase.
    tariffprice = models.FloatField(db_column='tariffPrice', blank=True, null=True)  # Field name made lowercase.
    chargingtimetariff = models.FloatField(db_column='chargingTimeTariff', blank=True, null=True)  # Field name made lowercase.
    parkingtimetariff = models.FloatField(db_column='parkingTimeTariff', blank=True, null=True)  # Field name made lowercase.
    approvalstatus = models.TextField(db_column='approvalStatus', blank=True, null=True)  # Field name made lowercase.
    financialtype = models.TextField(db_column='financialType', blank=True, null=True)  # Field name made lowercase.
    debitcdrid = models.TextField(db_column='debitCdrId', blank=True, null=True)  # Field name made lowercase.
    id = models.CharField(primary_key=True, max_length=255)
    startdate = models.DateTimeField(db_column='startDate', blank=True, null=True)  # Field name made lowercase.
    enddate = models.DateTimeField(db_column='endDate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'cdrdata'


class Cdrlocation(models.Model):
    id = models.CharField(primary_key=True, max_length=255)
    evseid = models.CharField(db_column='evseID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    powertype = models.CharField(db_column='powerType', max_length=255, blank=True, null=True)  # Field name made lowercase.
    countrycode = models.CharField(db_column='countryCode', max_length=255, blank=True, null=True)  # Field name made lowercase.
    partyid = models.CharField(db_column='partyId', max_length=255, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=255, blank=True, null=True)
    housenumber = models.CharField(db_column='houseNumber', max_length=255, blank=True, null=True)  # Field name made lowercase.
    street = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=255, blank=True, null=True)
    postal_code = models.CharField(max_length=255, blank=True, null=True)
    state = models.CharField(max_length=255, blank=True, null=True)
    country = models.CharField(max_length=255, blank=True, null=True)
    hotlinephonenumber = models.CharField(db_column='hotlinePhonenumber', max_length=255, blank=True, null=True)  # Field name made lowercase.
    coordinatesid = models.ForeignKey('Coordinates', models.DO_NOTHING, db_column='coordinatesID', blank=True, null=True)  # Field name made lowercase.
    timezone = models.CharField(db_column='timeZone', max_length=255, blank=True, null=True)  # Field name made lowercase.
    hasreimbursement = models.BooleanField(db_column='hasReimbursement', blank=True, null=True)  # Field name made lowercase.
    owner = models.TextField(db_column='Owner', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'cdrlocation'


class Chargepoint(models.Model):
    chargepoint_id = models.CharField(primary_key=True, max_length=255)
    name = models.CharField(max_length=255, blank=True, null=True)
    model = models.CharField(max_length=255, blank=True, null=True)
    serial_number = models.CharField(max_length=255, blank=True, null=True)
    firmware_version = models.CharField(max_length=255, blank=True, null=True)
    vendor = models.CharField(max_length=255, blank=True, null=True)
    power_type = models.CharField(max_length=2, blank=True, null=True)
    ou_name = models.CharField(max_length=255, blank=True, null=True)
    ou_code = models.CharField(max_length=255, blank=True, null=True)
    location = models.ForeignKey(Cdrlocation, models.DO_NOTHING, db_column='Location', blank=True, null=True)  # Field name made lowercase.
    number_of_connectors = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    mountingtype = models.CharField(db_column='mountingType', max_length=6, blank=True, null=True)  # Field name made lowercase.
    isinpayapp = models.BooleanField(db_column='IsInPayApp', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField()
    installationdate = models.DateField(db_column='InstallationDate', blank=True, null=True)  # Field name made lowercase.
    lastinspection = models.DateField(db_column='LastInspection', blank=True, null=True)  # Field name made lowercase.
    backoffice = models.TextField(db_column='BackOffice', blank=True, null=True)  # Field name made lowercase.
    ethernetconnectiontype = models.TextField(db_column='EthernetConnectionType', blank=True, null=True)  # Field name made lowercase.
    loadmanagement = models.TextField(db_column='LoadManagement', blank=True, null=True)  # Field name made lowercase.
    hasmaintenancecontract = models.BooleanField(db_column='HasMaintenanceContract', blank=True, null=True)  # Field name made lowercase.
    adhoctariffid = models.TextField(db_column='AdHocTariffID', blank=True, null=True)  # Field name made lowercase.
    allowanytoken = models.BooleanField(db_column='AllowAnyToken', blank=True, null=True)  # Field name made lowercase.
    displayname = models.TextField(db_column='DisplayName', blank=True, null=True)  # Field name made lowercase.
    productid = models.TextField(db_column='ProductID', blank=True, null=True)  # Field name made lowercase.
    roamingname = models.TextField(db_column='RoamingName', blank=True, null=True)  # Field name made lowercase.
    simcardnumber = models.TextField(db_column='SIMCardNumber', blank=True, null=True)  # Field name made lowercase.
    tariffid = models.TextField(db_column='TariffID', blank=True, null=True)  # Field name made lowercase.
    maxcapacityinkw = models.FloatField(db_column='maxCapacityInKw', blank=True, null=True)  # Field name made lowercase.
    visibleliveoverview = models.BooleanField(db_column='visibleLiveOverview')  # Field name made lowercase.
    contractstart = models.DateField(db_column='ContractStart', blank=True, null=True)  # Field name made lowercase.
    inmaintenance = models.BooleanField(db_column='InMaintenance', blank=True, null=True)  # Field name made lowercase.
    contractprice = models.FloatField(db_column='ContractPrice', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'chargepoint'


class Chargepointconfig(models.Model):
    chargepointid = models.CharField(db_column='chargepointID', primary_key=True, max_length=255)  # Field name made lowercase.
    fetchtimestamp = models.DateTimeField(db_column='fetchTimestamp', blank=True, null=True)  # Field name made lowercase.
    additionalrootcertificatecheck = models.TextField(db_column='AdditionalRootCertificateCheck', blank=True, null=True)  # Field name made lowercase.
    allowofflineautocharge = models.CharField(db_column='AllowOfflineAutocharge', max_length=5, blank=True, null=True)  # Field name made lowercase.
    allowofflinetxforunknownid = models.CharField(db_column='AllowOfflineTxForUnknownId', max_length=5, blank=True, null=True)  # Field name made lowercase.
    authorizationcacheenabled = models.CharField(db_column='AuthorizationCacheEnabled', max_length=5, blank=True, null=True)  # Field name made lowercase.
    authorizationkey = models.TextField(db_column='AuthorizationKey', blank=True, null=True)  # Field name made lowercase.
    authorizeremotetxrequests = models.CharField(db_column='AuthorizeRemoteTxRequests', max_length=5, blank=True, null=True)  # Field name made lowercase.
    centralcontractvalidationallowed = models.TextField(db_column='CentralContractValidationAllowed', blank=True, null=True)  # Field name made lowercase.
    certificatesignedmaxchainsize = models.IntegerField(db_column='CertificateSignedMaxChainSize', blank=True, null=True)  # Field name made lowercase.
    certificatestoremaxlength = models.IntegerField(db_column='CertificateStoreMaxLength', blank=True, null=True)  # Field name made lowercase.
    chargeprofilemaxstacklevel = models.IntegerField(db_column='ChargeProfileMaxStackLevel', blank=True, null=True)  # Field name made lowercase.
    chargingscheduleallowedchargingrateunit = models.CharField(db_column='ChargingScheduleAllowedChargingRateUnit', max_length=50, blank=True, null=True)  # Field name made lowercase.
    chargingschedulemaxperiods = models.IntegerField(db_column='ChargingScheduleMaxPeriods', blank=True, null=True)  # Field name made lowercase.
    clockaligneddatainterval = models.IntegerField(db_column='ClockAlignedDataInterval', blank=True, null=True)  # Field name made lowercase.
    cloudposidtagprefix = models.CharField(db_column='CloudPosIdTagPrefix', max_length=255, blank=True, null=True)  # Field name made lowercase.
    connectiontimeout = models.IntegerField(db_column='ConnectionTimeOut', blank=True, null=True)  # Field name made lowercase.
    connectorphaserotation = models.CharField(db_column='ConnectorPhaseRotation', max_length=50, blank=True, null=True)  # Field name made lowercase.
    connectorswitch3to1phasesupported = models.CharField(db_column='ConnectorSwitch3to1PhaseSupported', max_length=5, blank=True, null=True)  # Field name made lowercase.
    contractvalidationoffline = models.CharField(db_column='ContractValidationOffline', max_length=255, blank=True, null=True)  # Field name made lowercase.
    cponame = models.TextField(db_column='CpoName', blank=True, null=True)  # Field name made lowercase.
    currency = models.CharField(db_column='Currency', max_length=5, blank=True, null=True)  # Field name made lowercase.
    customcloudposidtag = models.CharField(db_column='CustomCloudPosIdtag', max_length=255, blank=True, null=True)  # Field name made lowercase.
    customdisplaycostandprice = models.TextField(db_column='CustomDisplayCostAndPrice', blank=True, null=True)  # Field name made lowercase.
    customidlefeeafterstop = models.CharField(db_column='CustomIdleFeeAfterStop', max_length=5, blank=True, null=True)  # Field name made lowercase.
    customlocalidtag = models.CharField(db_column='CustomLocalIdtag', max_length=255, blank=True, null=True)  # Field name made lowercase.
    customposidtag = models.CharField(db_column='CustomPosIdtag', max_length=255, blank=True, null=True)  # Field name made lowercase.
    defaultprice = models.TextField(db_column='DefaultPrice', blank=True, null=True)  # Field name made lowercase.
    freevend = models.CharField(db_column='FreeVend', max_length=255, blank=True, null=True)  # Field name made lowercase.
    freevendidtag = models.CharField(db_column='FreeVendIdTag', max_length=255, blank=True, null=True)  # Field name made lowercase.
    getconfigurationmaxkeys = models.IntegerField(db_column='GetConfigurationMaxKeys', blank=True, null=True)  # Field name made lowercase.
    guiconnectorledcolors = models.TextField(db_column='GUIConnectorLEDColors', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    heartbeatinterval = models.IntegerField(db_column='HeartbeatInterval', blank=True, null=True)  # Field name made lowercase.
    id = models.CharField(db_column='ID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    iso15118pncenabled = models.CharField(db_column='ISO15118PnCEnabled', max_length=255, blank=True, null=True)  # Field name made lowercase.
    limitofflinecharging = models.CharField(db_column='LimitOfflineCharging', max_length=50, blank=True, null=True)  # Field name made lowercase.
    localauthlistenabled = models.CharField(db_column='LocalAuthListEnabled', max_length=5, blank=True, null=True)  # Field name made lowercase.
    localauthlistmaxlength = models.IntegerField(db_column='LocalAuthListMaxLength', blank=True, null=True)  # Field name made lowercase.
    localauthorizeoffline = models.CharField(db_column='LocalAuthorizeOffline', max_length=5, blank=True, null=True)  # Field name made lowercase.
    localpreauthorize = models.CharField(db_column='LocalPreAuthorize', max_length=5, blank=True, null=True)  # Field name made lowercase.
    localstartidtagtype = models.CharField(db_column='localStartidtagtype', max_length=255, blank=True, null=True)  # Field name made lowercase.
    maxchargecurrentlimit = models.CharField(db_column='MaxChargeCurrentLimit', max_length=255, blank=True, null=True)  # Field name made lowercase.
    maxchargingprofilesinstalled = models.IntegerField(db_column='MaxChargingProfilesInstalled', blank=True, null=True)  # Field name made lowercase.
    maxnumberofallowofflinecharging = models.IntegerField(db_column='MaxNumberOfAllowOfflineCharging', blank=True, null=True)  # Field name made lowercase.
    maxtimeofallowofflinecharging = models.IntegerField(db_column='MaxTimeOfAllowOfflineCharging', blank=True, null=True)  # Field name made lowercase.
    metervaluesaligneddata = models.TextField(db_column='MeterValuesAlignedData', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    metervaluespersecondmode = models.CharField(db_column='MeterValuesPerSecondMode', max_length=255, blank=True, null=True)  # Field name made lowercase.
    metervaluessampleddata = models.TextField(db_column='MeterValuesSampledData', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    metervaluesampleinterval = models.IntegerField(db_column='MeterValueSampleInterval', blank=True, null=True)  # Field name made lowercase.
    nexttimeoffsettransitiondatetime = models.TextField(db_column='NextTimeOffsetTransitionDateTime', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    numberofconnectors = models.IntegerField(db_column='NumberOfConnectors', blank=True, null=True)  # Field name made lowercase.
    offlinechargecurrent = models.CharField(db_column='OfflineChargeCurrent', max_length=255, blank=True, null=True)  # Field name made lowercase.
    ocppurlprofile = models.CharField(db_column='OcppUrlProfile', max_length=255, blank=True, null=True)  # Field name made lowercase.
    plugandchargemode = models.CharField(db_column='PlugandChargeMode', max_length=255, blank=True, null=True)  # Field name made lowercase.
    posidtagprefix = models.TextField(db_column='PosIdTagPrefix', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    posidtagsuffixorder = models.TextField(db_column='PosIdTagSuffixOrder', blank=True, null=True)  # Field name made lowercase.
    qrcodeofconnector1 = models.TextField(db_column='QrCodeOfConnector1', blank=True, null=True)  # Field name made lowercase.
    qrcodeofconnector2 = models.TextField(db_column='QrCodeOfConnector2', blank=True, null=True)  # Field name made lowercase.
    randomdelaymaxlimit = models.CharField(db_column='RandomDelayMaxLimit', max_length=255, blank=True, null=True)  # Field name made lowercase.
    randomdelaystartmode = models.CharField(db_column='RandomDelayStartMode', max_length=255, blank=True, null=True)  # Field name made lowercase.
    reconnectnotsendboot = models.CharField(db_column='ReconnectNotSendBoot', max_length=50, blank=True, null=True)  # Field name made lowercase.
    reserveconnectorzerosupported = models.CharField(db_column='ReserveConnectorZeroSupported', max_length=5, blank=True, null=True)  # Field name made lowercase.
    resetretries = models.CharField(db_column='ResetRetries', max_length=50, blank=True, null=True)  # Field name made lowercase.
    securityprofile = models.TextField(db_column='SecurityProfile', blank=True, null=True)  # Field name made lowercase.
    seccleafsubjectcommonname = models.CharField(db_column='SeccLeafSubjectCommonName', max_length=255, blank=True, null=True)  # Field name made lowercase.
    seccleafsubjectcountry = models.CharField(db_column='SeccLeafSubjectCountry', max_length=255, blank=True, null=True)  # Field name made lowercase.
    seccleafsubjectorganization = models.CharField(db_column='SeccLeafSubjectOrganization', max_length=255, blank=True, null=True)  # Field name made lowercase.
    sendlocallistmaxlength = models.IntegerField(db_column='SendLocalListMaxLength', blank=True, null=True)  # Field name made lowercase.
    sendocmfonstoptransaction = models.CharField(db_column='SendOcmfOnStopTransaction', max_length=50, blank=True, null=True)  # Field name made lowercase.
    serverdomain = models.TextField(db_column='ServerDomain', blank=True, null=True)  # Field name made lowercase.
    stoptransactiononevsidedisconnect = models.CharField(db_column='StopTransactionOnEVSideDisconnect', max_length=5, blank=True, null=True)  # Field name made lowercase.
    stoptxnaligneddata = models.TextField(db_column='StopTxnAlignedData', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    stoptxnaligneddatamaxlength = models.IntegerField(db_column='StopTxnAlignedDataMaxLength', blank=True, null=True)  # Field name made lowercase.
    stoptransactiononinvalidid = models.CharField(db_column='StopTransactionOnInvalidId', max_length=5, blank=True, null=True)  # Field name made lowercase.
    stoptxnsampleddata = models.TextField(db_column='StopTxnSampledData', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    supplyphases = models.CharField(db_column='SupplyPhases', max_length=255, blank=True, null=True)  # Field name made lowercase.
    supportedfeatureprofiles = models.TextField(db_column='SupportedFeatureProfiles', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    timeoffset = models.TextField(db_column='TimeOffset', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    timeoffsetnexttransition = models.TextField(db_column='TimeOffsetNextTransition', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    transactionmessageattempts = models.IntegerField(db_column='TransactionMessageAttempts', blank=True, null=True)  # Field name made lowercase.
    transactionmessageretryinterval = models.IntegerField(db_column='TransactionMessageRetryInterval', blank=True, null=True)  # Field name made lowercase.
    timezone = models.TextField(db_column='TimeZone', blank=True, null=True)  # Field name made lowercase.
    unlockconnectoronevsidedisconnect = models.CharField(db_column='UnlockConnectorOnEVSideDisconnect', max_length=5, blank=True, null=True)  # Field name made lowercase.
    vfcustomizedsupported = models.TextField(db_column='VFCustomizedSupported', blank=True, null=True)  # Field name made lowercase.
    websocketpinginterval = models.IntegerField(db_column='WebSocketPingInterval', blank=True, null=True)  # Field name made lowercase.
    wifilinkinfo = models.CharField(db_column='WifiLinkInfo', max_length=255, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'chargepointConfig'


class Chargepointstatus(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    chargepointid = models.CharField(db_column='chargepointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=255, blank=True, null=True)
    connector = models.IntegerField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=255, blank=True, null=True)
    statuserror = models.CharField(db_column='statusError', max_length=255, blank=True, null=True)  # Field name made lowercase.
    statustime = models.DateTimeField(db_column='statusTime', blank=True, null=True)  # Field name made lowercase.
    networkstatus = models.CharField(db_column='networkStatus', max_length=7, blank=True, null=True)  # Field name made lowercase.
    networkstatustime = models.DateTimeField(db_column='networkStatusTime', blank=True, null=True)  # Field name made lowercase.
    organizationalunitcode = models.TextField(db_column='organizationalUnitCode', blank=True, null=True)  # Field name made lowercase.
    organizationalunitname = models.TextField(db_column='organizationalUnitName', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'chargepointStatus'


class Chargepointsetting(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    chargepointid = models.CharField(db_column='chargepointID', max_length=255)  # Field name made lowercase.
    email = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'chargepointsetting'


class Chargingperiod(models.Model):
    cdrid = models.ForeignKey(Cdrdata, models.DO_NOTHING, db_column='cdrID')  # Field name made lowercase.
    timestamp = models.DateTimeField(blank=True, null=True)
    deltakwh = models.FloatField(db_column='deltaKwh', blank=True, null=True)  # Field name made lowercase.
    absolutekwh = models.FloatField(db_column='absoluteKwh', blank=True, null=True)  # Field name made lowercase.
    price = models.FloatField(blank=True, null=True)
    parkingtimeminutes = models.IntegerField(db_column='parkingTimeMinutes', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'chargingperiod'


class Connectordetails(models.Model):
    chargepointid = models.ForeignKey(Chargepoint, models.DO_NOTHING, db_column='chargepointID')  # Field name made lowercase.
    connector = models.IntegerField()
    preset = models.TextField(blank=True, null=True)
    standard = models.TextField(blank=True, null=True)
    format = models.TextField(blank=True, null=True)
    powertype = models.CharField(db_column='powerType', max_length=2)  # Field name made lowercase.
    tariffcode = models.TextField(db_column='tariffCode', blank=True, null=True)  # Field name made lowercase.
    voltage = models.IntegerField(blank=True, null=True)
    amperage = models.IntegerField(blank=True, null=True)
    power = models.IntegerField(blank=True, null=True)
    qrcode = models.TextField(db_column='qrCode', blank=True, null=True)  # Field name made lowercase.
    created = models.DateTimeField()
    updated = models.DateTimeField()
    qrpayments = models.BooleanField(db_column='QRPayments')  # Field name made lowercase.
    minimumtransactionfee = models.FloatField(db_column='minimumTransactionFee')  # Field name made lowercase.
    evseid = models.CharField(db_column='evseID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    priority = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'connectordetails'


class Coordinates(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()

    class Meta:
        managed = False
        db_table = 'coordinates'


class Dashboardpreferences(models.Model):
    pk = models.CompositePrimaryKey('userID', 'key')
    userid = models.CharField(db_column='userID', max_length=100)  # Field name made lowercase.
    key = models.CharField(max_length=200)
    value = models.TextField()
    updatedat = models.DateTimeField(db_column='updatedAt')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'dashboardPreferences'

class Organizationalunits(models.Model):
    id = models.CharField(primary_key=True, max_length=900)
    parentid = models.TextField(db_column='parentID', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(blank=True, null=True)
    code = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=8, blank=True, null=True)
    energymetergatewayid = models.TextField(db_column='energymeterGatewayID', blank=True, null=True)  # Field name made lowercase.
    gatewayprovider = models.TextField(db_column='GatewayProvider', blank=True, null=True)  # Field name made lowercase.
    has_api_access = models.BooleanField()
    pricemarkupctperkwh = models.FloatField(db_column='PriceMarkupCtPerKwh')  # Field name made lowercase.


    class Meta:
        managed = False
        db_table = 'organizationalUnits'

class Energymeters(models.Model):
    energymeterid = models.CharField(db_column='energyMeterID', primary_key=True, max_length=900)  # Field name made lowercase.
    name = models.TextField(blank=True, null=True)
    gatewayid = models.TextField(db_column='gatewayID', blank=True, null=True)  # Field name made lowercase.
    id = models.AutoField(db_column='ID')  # Field name made lowercase.
    metertype = models.CharField(max_length=255, blank=True, null=True)
    status = models.TextField(db_column='Status', blank=True, null=True)  # Field name made lowercase.
    statustimestamp = models.DateTimeField(db_column='StatusTimestamp', blank=True, null=True)  # Field name made lowercase.
    organizationalunit = models.ForeignKey(Organizationalunits)

    class Meta:
        managed = False
        db_table = 'energyMeters'

class Energymetervalues(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    timestamp = models.DateTimeField(blank=True, null=True)
    energymeterid = models.CharField(db_column='energyMeterID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    consumedenergy = models.FloatField(db_column='consumedEnergy', blank=True, null=True)  # Field name made lowercase.
    deliveredenergy = models.FloatField(db_column='deliveredEnergy', blank=True, null=True)  # Field name made lowercase.
    sourcetype = models.CharField(db_column='sourceType', max_length=255, blank=True, null=True)  # Field name made lowercase.
    voltage_l1 = models.FloatField(blank=True, null=True)
    voltage_l2 = models.FloatField(blank=True, null=True)
    voltage_l3 = models.FloatField(blank=True, null=True)
    apparent_current_l1 = models.FloatField(blank=True, null=True)
    apparent_current_l2 = models.FloatField(blank=True, null=True)
    apparent_current_l3 = models.FloatField(blank=True, null=True)
    real_power_l1 = models.FloatField(blank=True, null=True)
    real_power_l2 = models.FloatField(blank=True, null=True)
    real_power_l3 = models.FloatField(blank=True, null=True)
    real_power_sum = models.FloatField(blank=True, null=True)
    frequency = models.FloatField(blank=True, null=True)

    energymeter = models.ForeignKey(Energymeters)

    class Meta:
        managed = False
        db_table = 'energyMeterValues'


class Energymetervaluestest(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    timestamp = models.DateTimeField(blank=True, null=True)
    energymeterid = models.CharField(db_column='energyMeterID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    consumedenergy = models.FloatField(db_column='consumedEnergy', blank=True, null=True)  # Field name made lowercase.
    deliveredenergy = models.FloatField(db_column='deliveredEnergy', blank=True, null=True)  # Field name made lowercase.
    sourcetype = models.CharField(db_column='sourceType', max_length=255, blank=True, null=True)  # Field name made lowercase.
    voltage_l1 = models.FloatField(blank=True, null=True)
    voltage_l2 = models.FloatField(blank=True, null=True)
    voltage_l3 = models.FloatField(blank=True, null=True)
    apparent_current_l1 = models.FloatField(blank=True, null=True)
    apparent_current_l2 = models.FloatField(blank=True, null=True)
    apparent_current_l3 = models.FloatField(blank=True, null=True)
    real_power_l1 = models.FloatField(blank=True, null=True)
    real_power_l2 = models.FloatField(blank=True, null=True)
    real_power_l3 = models.FloatField(blank=True, null=True)
    real_power_sum = models.FloatField(blank=True, null=True)
    frequency = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'energyMeterValuesTest'


class EnergymetervaluesOld(models.Model):
    timestamp = models.DateTimeField(blank=True, null=True)
    energymeterid = models.TextField(db_column='energyMeterID', blank=True, null=True)  # Field name made lowercase.
    consumedenergy = models.FloatField(db_column='consumedEnergy', blank=True, null=True)  # Field name made lowercase.
    deliveredenergy = models.FloatField(db_column='deliveredEnergy', blank=True, null=True)  # Field name made lowercase.
    sourcetype = models.TextField(db_column='sourceType', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'energyMeterValues_old'



class Inactivechargepoints(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    chargepointid = models.CharField(db_column='chargepointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    deletedate = models.DateTimeField(db_column='deleteDate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'inactiveChargepoints'


class Locations(models.Model):
    id = models.CharField(db_column='ID', primary_key=True, max_length=900)  # Field name made lowercase.
    name = models.TextField(blank=True, null=True)
    chargepointids = models.TextField(db_column='chargepointIDs', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    energymeterids = models.TextField(db_column='energyMeterIDs', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    gatewayid = models.TextField(db_column='gatewayID', blank=True, null=True)  # Field name made lowercase.
    gatewayname = models.TextField(db_column='gatewayName', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'locations'


class Metervalueschargepoints(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    transactionid = models.CharField(db_column='transactionID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    chargepointid = models.CharField(db_column='chargepointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    timestamp = models.DateTimeField(blank=True, null=True)
    metervalue = models.FloatField(blank=True, null=True)
    sourcetype = models.CharField(db_column='sourceType', max_length=20, blank=True, null=True)  # Field name made lowercase.
    voltagel1 = models.FloatField(db_column='voltageL1', blank=True, null=True)  # Field name made lowercase.
    voltagel2 = models.FloatField(db_column='voltageL2', blank=True, null=True)  # Field name made lowercase.
    voltagel3 = models.FloatField(db_column='voltageL3', blank=True, null=True)  # Field name made lowercase.
    currentl1import = models.FloatField(db_column='currentL1Import', blank=True, null=True)  # Field name made lowercase.
    currentl2import = models.FloatField(db_column='currentL2Import', blank=True, null=True)  # Field name made lowercase.
    currentl3import = models.FloatField(db_column='currentL3Import', blank=True, null=True)  # Field name made lowercase.
    currentl1export = models.FloatField(db_column='currentL1Export', blank=True, null=True)  # Field name made lowercase.
    currentl2export = models.FloatField(db_column='currentL2Export', blank=True, null=True)  # Field name made lowercase.
    currentl3export = models.FloatField(db_column='currentL3Export', blank=True, null=True)  # Field name made lowercase.
    poweractiveinput = models.FloatField(db_column='powerActiveInput', blank=True, null=True)  # Field name made lowercase.
    soc = models.FloatField(db_column='SOC', blank=True, null=True)  # Field name made lowercase.
    deltakwh = models.FloatField(db_column='deltaKwh', blank=True, null=True)  # Field name made lowercase.
    absolutekwh = models.FloatField(db_column='absoluteKwh', blank=True, null=True)  # Field name made lowercase.
    currentimport = models.FloatField(db_column='currentImport', blank=True, null=True)  # Field name made lowercase.
    voltage = models.FloatField(blank=True, null=True)
    poweroffered = models.FloatField(db_column='powerOffered', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'metervaluesChargepoints'


class Networkstatus(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    timestamp = models.DateTimeField(blank=True, null=True)
    chargepointid = models.CharField(db_column='chargepointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(max_length=10, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'networkStatus'


class NetworkstatusOld(models.Model):
    timestamp = models.DateTimeField(blank=True, null=True)
    chargepointid = models.CharField(db_column='chargepointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(max_length=10, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'networkStatus_old'


class Networkstatusloadmanagementsystem(models.Model):
    timestamp = models.DateTimeField()
    meterid = models.CharField(db_column='meterId', max_length=255)  # Field name made lowercase.
    type = models.CharField(max_length=255)
    status = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'networkstatusloadmanagementsystem'


class Operationalstatus(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    timestamp = models.DateTimeField(blank=True, null=True)
    chargepointid = models.CharField(db_column='chargepointID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    status = models.CharField(max_length=255, blank=True, null=True)
    errorcode = models.CharField(db_column='errorCode', max_length=255, blank=True, null=True)  # Field name made lowercase.
    statuschange = models.CharField(db_column='statusChange', max_length=255, blank=True, null=True)  # Field name made lowercase.
    errorinfo = models.CharField(db_column='errorInfo', max_length=255, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'operationalStatus'


class Plansubscriptions(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    ou_id = models.CharField(max_length=255)
    plan = models.ForeignKey('Subscriptionplans', models.DO_NOTHING)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=10)
    price_override = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'plansubscriptions'


class Priceinfo(models.Model):
    startprice = models.FloatField(db_column='startPrice')  # Field name made lowercase.
    energyprice = models.FloatField(db_column='energyPrice')  # Field name made lowercase.
    totalparkingtimeinminutes = models.IntegerField(db_column='totalParkingTimeInMinutes')  # Field name made lowercase.
    totalparkingtimesteps = models.IntegerField(db_column='totalParkingTimeSteps')  # Field name made lowercase.
    parkingtimeprice = models.FloatField(db_column='parkingTimePrice')  # Field name made lowercase.
    totalchargingtimeinminutes = models.IntegerField(db_column='totalChargingTimeInMinutes')  # Field name made lowercase.
    totalchargingtimesteps = models.IntegerField(db_column='totalChargingTimeSteps')  # Field name made lowercase.
    chargingtimeprice = models.FloatField(db_column='chargingTimePrice')  # Field name made lowercase.
    totalprice = models.FloatField(db_column='totalPrice')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'priceinfo'


class Sessions(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    chargepointid = models.CharField(db_column='chargepointID', max_length=255)  # Field name made lowercase.
    connector = models.IntegerField()
    ou = models.CharField(max_length=255, blank=True, null=True)
    sessionid = models.CharField(db_column='sessionID', max_length=255)  # Field name made lowercase.
    transactionid = models.CharField(db_column='transactionID', max_length=255)  # Field name made lowercase.
    starttime = models.DateTimeField(db_column='startTime', blank=True, null=True)  # Field name made lowercase.
    endtime = models.DateTimeField(db_column='endTime', blank=True, null=True)  # Field name made lowercase.
    totalenergy = models.FloatField(db_column='totalEnergy', blank=True, null=True)  # Field name made lowercase.
    totalcosts = models.FloatField(db_column='totalCosts', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(max_length=15, blank=True, null=True)
    metervaluestart = models.FloatField(db_column='metervalueStart', blank=True, null=True)  # Field name made lowercase.
    metervalueend = models.FloatField(db_column='metervalueEnd', blank=True, null=True)  # Field name made lowercase.
    idtag = models.CharField(db_column='IDtag', max_length=255, blank=True, null=True)  # Field name made lowercase.
    uid = models.CharField(max_length=255, blank=True, null=True)
    authreference = models.CharField(db_column='authReference', max_length=255, blank=True, null=True)  # Field name made lowercase.
    tokentype = models.CharField(db_column='tokenType', max_length=255, blank=True, null=True)  # Field name made lowercase.
    contractid = models.CharField(db_column='contractID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    authmethod = models.CharField(db_column='authMethod', max_length=255, blank=True, null=True)  # Field name made lowercase.
    providercountrycode = models.CharField(db_column='providerCountryCode', max_length=255, blank=True, null=True)  # Field name made lowercase.
    providerpartyid = models.CharField(db_column='providerPartyID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    roamingplatformtype = models.CharField(db_column='roamingPlatformType', max_length=255, blank=True, null=True)  # Field name made lowercase.
    authorizationstate = models.CharField(db_column='authorizationState', max_length=255, blank=True, null=True)  # Field name made lowercase.
    tariffname = models.CharField(db_column='tariffName', max_length=255, blank=True, null=True)  # Field name made lowercase.
    starttariff = models.FloatField(db_column='startTariff', blank=True, null=True)  # Field name made lowercase.
    tariffprice = models.FloatField(db_column='tariffPrice', blank=True, null=True)  # Field name made lowercase.
    startprice = models.FloatField(db_column='startPrice', blank=True, null=True)  # Field name made lowercase.
    energyprice = models.FloatField(db_column='energyPrice', blank=True, null=True)  # Field name made lowercase.
    parkingtimeprice = models.FloatField(db_column='parkingTimePrice', blank=True, null=True)  # Field name made lowercase.
    chargingtimeprice = models.FloatField(db_column='chargingTimePrice', blank=True, null=True)  # Field name made lowercase.
    sourcetype = models.CharField(db_column='sourceType', max_length=20, blank=True, null=True)  # Field name made lowercase.
    roaming = models.BooleanField(blank=True, null=True)
    platformconnectionname = models.CharField(db_column='platformConnectionName', max_length=255, blank=True, null=True)  # Field name made lowercase.
    calculatedenergycosts = models.FloatField(db_column='CalculatedEnergyCosts', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'sessions'


class Startedbyinfo(models.Model):
    tokeninfouid = models.CharField(db_column='tokenInfoUid', max_length=255, blank=True, null=True)  # Field name made lowercase.
    roamingplatformtype = models.CharField(db_column='roamingPlatformType', max_length=255, blank=True, null=True)  # Field name made lowercase.
    authorizationstate = models.CharField(db_column='authorizationState', max_length=255, blank=True, null=True)  # Field name made lowercase.
    roamingplatform_connection_id = models.CharField(db_column='roamingPlatform_connection_id', max_length=255, blank=True, null=True)  # Field name made lowercase.
    isguestusage = models.BooleanField(db_column='isGuestUsage', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'startedbyinfo'


class Subscriptionplans(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.CharField(unique=True, max_length=100)
    price_per_connector = models.FloatField()
    minimum_commitment = models.IntegerField()
    features_json = models.TextField()
    max_users = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subscriptionplans'


class Sysdiagrams(models.Model):
    name = models.CharField(max_length=128)
    principal_id = models.IntegerField()
    diagram_id = models.AutoField(primary_key=True)
    version = models.IntegerField(blank=True, null=True)
    definition = models.BinaryField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sysdiagrams'
        unique_together = (('principal_id', 'name'),)


class Tariffs(models.Model):
    tariffid = models.CharField(db_column='TariffID', primary_key=True, max_length=255)  # Field name made lowercase.
    tenantid = models.CharField(db_column='TenantID', max_length=255, blank=True, null=True)  # Field name made lowercase.
    tariffname = models.CharField(db_column='TariffName', max_length=255)  # Field name made lowercase.
    starttariff = models.FloatField(db_column='StartTariff')  # Field name made lowercase.
    tariffprice = models.FloatField(db_column='TariffPrice')  # Field name made lowercase.
    parkingtariff = models.FloatField(db_column='ParkingTariff', blank=True, null=True)  # Field name made lowercase.
    parkingstepsizeinminutes = models.IntegerField(db_column='ParkingStepSizeInMinutes', blank=True, null=True)  # Field name made lowercase.
    parkinggraceperiodinminutes = models.IntegerField(db_column='ParkingGracePeriodInMinutes', blank=True, null=True)  # Field name made lowercase.
    parkingalwaysactiveafterinminutes = models.IntegerField(db_column='ParkingAlwaysActiveAfterInMinutes', blank=True, null=True)  # Field name made lowercase.
    timetariff = models.FloatField(db_column='TimeTariff', blank=True, null=True)  # Field name made lowercase.
    timestepsizeinminutes = models.IntegerField(db_column='TimeStepSizeInMinutes', blank=True, null=True)  # Field name made lowercase.
    timegraceperiodinminutes = models.IntegerField(db_column='TimeGracePeriodInMinutes', blank=True, null=True)  # Field name made lowercase.
    currencycode = models.CharField(db_column='CurrencyCode', max_length=3)  # Field name made lowercase.
    createdat = models.DateTimeField(db_column='CreatedAt')  # Field name made lowercase.
    lastupdated = models.DateTimeField(db_column='LastUpdated', blank=True, null=True)  # Field name made lowercase.
    ocpiid = models.CharField(db_column='ocpiId', max_length=255, blank=True, null=True)  # Field name made lowercase.
    vat = models.FloatField(db_column='VAT', blank=True, null=True)  # Field name made lowercase.
    usagetype = models.CharField(db_column='usageType', max_length=50, blank=True, null=True)  # Field name made lowercase.
    tarifftype = models.CharField(db_column='tariffType', max_length=50, blank=True, null=True)  # Field name made lowercase.
    country_code = models.CharField(max_length=2, blank=True, null=True)
    parkingtariffrestrictions = models.CharField(db_column='parkingTariffRestrictions', max_length=255, blank=True, null=True)  # Field name made lowercase.
    externalreference = models.CharField(db_column='externalReference', max_length=255, blank=True, null=True)  # Field name made lowercase.
    ou = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tariffs'


class Testmetervalueschargepoint(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    transactionid = models.TextField(db_column='transactionID', blank=True, null=True)  # Field name made lowercase.
    chargepointid = models.TextField(db_column='chargepointID', blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    timestamp = models.DateTimeField(blank=True, null=True)
    metervalue = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'testMetervaluesChargepoint'


class Testsession(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    sessionid = models.TextField(db_column='sessionID', blank=True, null=True)  # Field name made lowercase.
    transactionid = models.TextField(db_column='transactionID', blank=True, null=True)  # Field name made lowercase.
    chargepointid = models.TextField(db_column='chargepointID', blank=True, null=True)  # Field name made lowercase.
    connector = models.IntegerField(blank=True, null=True)
    ou = models.TextField(blank=True, null=True)
    status = models.TextField(blank=True, null=True)
    starttime = models.DateTimeField(db_column='startTime', blank=True, null=True)  # Field name made lowercase.
    endtime = models.DateTimeField(db_column='endTime', blank=True, null=True)  # Field name made lowercase.
    startmetervalue = models.FloatField(db_column='startMetervalue', blank=True, null=True)  # Field name made lowercase.
    endmetervalue = models.FloatField(db_column='endMetervalue', blank=True, null=True)  # Field name made lowercase.
    totalenergy = models.FloatField(db_column='totalEnergy', blank=True, null=True)  # Field name made lowercase.
    idtag = models.TextField(db_column='IDtag', blank=True, null=True)  # Field name made lowercase.
    uid = models.TextField(blank=True, null=True)
    authreference = models.TextField(db_column='authReference', blank=True, null=True)  # Field name made lowercase.
    tokentype = models.TextField(db_column='tokenType', blank=True, null=True)  # Field name made lowercase.
    contractid = models.TextField(db_column='contractID', blank=True, null=True)  # Field name made lowercase.
    authmethod = models.TextField(db_column='authMethod', blank=True, null=True)  # Field name made lowercase.
    providercountrycode = models.CharField(db_column='providerCountryCode', max_length=50, blank=True, null=True)  # Field name made lowercase.
    providerpartyid = models.TextField(db_column='providerPartyID', blank=True, null=True)  # Field name made lowercase.
    roamingplatformtype = models.TextField(db_column='roamingPlatformType', blank=True, null=True)  # Field name made lowercase.
    authorizationstate = models.TextField(db_column='authorizationState', blank=True, null=True)  # Field name made lowercase.
    tariffid = models.TextField(db_column='tariffID', blank=True, null=True)  # Field name made lowercase.
    starttariff = models.FloatField(db_column='startTariff', blank=True, null=True)  # Field name made lowercase.
    tarifprice = models.FloatField(db_column='tarifPrice', blank=True, null=True)  # Field name made lowercase.
    startprice = models.FloatField(db_column='startPrice', blank=True, null=True)  # Field name made lowercase.
    energyprice = models.FloatField(db_column='energyPrice', blank=True, null=True)  # Field name made lowercase.
    parkingtimeprice = models.FloatField(db_column='parkingTimePrice', blank=True, null=True)  # Field name made lowercase.
    chargingtimeprice = models.FloatField(db_column='chargingTimePrice', blank=True, null=True)  # Field name made lowercase.
    totalprice = models.FloatField(db_column='totalPrice', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'testSession'


class Tokeninfo(models.Model):
    uid = models.CharField(max_length=255)
    authreference = models.TextField(db_column='authReference', blank=True, null=True)  # Field name made lowercase.
    tokentype = models.TextField(db_column='tokenType', blank=True, null=True)  # Field name made lowercase.
    contractid = models.TextField(db_column='contractID', blank=True, null=True)  # Field name made lowercase.
    authmethod = models.TextField(db_column='authMethod', blank=True, null=True)  # Field name made lowercase.
    providercountrycode = models.TextField(db_column='providerCountryCode', blank=True, null=True)  # Field name made lowercase.
    providerpartyid = models.TextField(db_column='providerPartyId', blank=True, null=True)  # Field name made lowercase.
    tokenouid = models.TextField(db_column='tokenOuID', blank=True, null=True)  # Field name made lowercase.
    tokenouname = models.TextField(db_column='tokenOuName', blank=True, null=True)  # Field name made lowercase.
    tokenou = models.TextField(db_column='tokenOu', blank=True, null=True)  # Field name made lowercase.
    localgroupid = models.CharField(db_column='localGroupId', max_length=255, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=255, blank=True, null=True)
    licenseplate = models.CharField(db_column='licensePlate', max_length=255, blank=True, null=True)  # Field name made lowercase.
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tokeninfo'


class Users(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    username = models.TextField(blank=True, null=True)
    email = models.TextField(blank=True, null=True)
    chargepointids = models.TextField(db_column='chargepointIDs', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    chargepointidsmailoffline = models.TextField(db_column='chargepointIDsMailOffline', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    chargepointidsmailofflinelate = models.TextField(db_column='chargepointIDsMailOfflineLate', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    chargepointidsmailstatus = models.TextField(db_column='chargepointIDsMailStatus', blank=True, null=True)  # Field name made lowercase.
    chargepointidsmailpreparing = models.TextField(db_column='chargepointIdsMailPreparing', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    organizationunit = models.TextField(db_column='organizationUnit', blank=True, null=True)  # Field name made lowercase.
    chargepointidsmailsoc = models.TextField(db_column='ChargepointIDsMailSOC', blank=True, null=True)  # Field name made lowercase.
    chargepointidssessionnotfullycharged = models.TextField(db_column='ChargepointIdsSessionNotFullyCharged', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'users'


class Userwarning(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    username = models.TextField(blank=True, null=True)
    warningtype = models.TextField(db_column='warningType', blank=True, null=True)  # Field name made lowercase.
    email = models.TextField(blank=True, null=True)
    chargepointid = models.TextField(db_column='chargepointID', blank=True, null=True)  # Field name made lowercase.
    timespan = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'userwarning'
