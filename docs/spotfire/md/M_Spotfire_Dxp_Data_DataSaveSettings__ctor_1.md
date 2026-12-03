# DataSaveSettings Constructor (DataManager, DataSaveSettings)

| DataSaveSettings Constructor (DataManager, DataSaveSettings) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[DataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md)class.

            Combines the default save settings for a Data Manager with

            an old (possibly outdated) set of settings. This is used create a new[DataSaveSettings](T_Spotfire_Dxp_Data_DataSaveSettings.md)where all the obsolete settings has been removed but the valid settings are still there.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataSaveSettings Class](T_Spotfire_Dxp_Data_DataSaveSettings.md)DataSaveSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)