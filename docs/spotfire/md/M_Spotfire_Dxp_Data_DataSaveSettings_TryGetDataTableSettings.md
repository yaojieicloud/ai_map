# DataSaveSettingsTryGetDataTableSettings Method

| DataSaveSettingsTryGetDataTableSettings Method | Spotfire 15.1 API Reference |
| --- | --- |
Try and get the settings for a specified table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetDataTableSettings( Guid tableId, out DataTableSaveSettings tableSettings )
```

##### Parameters
tableIdType:SystemGuidThe table identifier.tableSettingsType:[Spotfire.Dxp.DataDataTableSaveSettings](T_Spotfire_Dxp_Data_DataTableSaveSettings.md)The table settings will be assigned to this parameter

            if found, null will be assigned otherwise.
##### Return Value
Type:BooleanTrue is the table was present.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataSaveSettings Class](T_Spotfire_Dxp_Data_DataSaveSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)