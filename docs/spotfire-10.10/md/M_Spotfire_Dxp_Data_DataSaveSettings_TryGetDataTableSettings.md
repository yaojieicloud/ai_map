# DataSaveSettingsTryGetDataTableSettings Method

| DataSaveSettingsTryGetDataTableSettings Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try and get the settings for a specified table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSaveSettings Class](T_Spotfire_Dxp_Data_DataSaveSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)