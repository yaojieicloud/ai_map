# DataSaveSettings Constructor (DataManager, DataSaveSettings)

| DataSaveSettings Constructor (DataManager, DataSaveSettings) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[DataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md)class.

            Combines the default save settings for a Data Manager with

            an old (possibly outdated) set of settings. This is used create a new[DataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md)where all the obsolete settings has been removed but the valid settings are still there.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSaveSettings Class](T_Spotfire_Dxp_Data_DataSaveSettings.md)DataSaveSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)