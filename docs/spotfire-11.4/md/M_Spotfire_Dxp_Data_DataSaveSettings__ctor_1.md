# DataSaveSettings Constructor (DataManager, DataSaveSettings)

| DataSaveSettings Constructor (DataManager, DataSaveSettings) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[DataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md)class.

            Combines the default save settings for a Data Manager with

            an old (possibly outdated) set of settings. This is used create a new[DataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md)where all the obsolete settings has been removed but the valid settings are still there.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataSaveSettings( DataManager dataManager, DataSaveSettings oldSettings )
```

##### Parameters
dataManagerType:[Spotfire.Dxp.DataDataManager](T_Spotfire_Dxp_Data_DataManager.md)The data manager.oldSettingsType:[Spotfire.Dxp.DataDataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md)The previous settings.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSaveSettings Class](T_Spotfire_Dxp_Data_DataSaveSettings.md)DataSaveSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)