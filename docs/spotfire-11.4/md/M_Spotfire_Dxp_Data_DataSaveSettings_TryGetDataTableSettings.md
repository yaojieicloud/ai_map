# DataSaveSettingsTryGetDataTableSettings Method

| DataSaveSettingsTryGetDataTableSettings Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try and get the settings for a specified table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSaveSettings Class](T_Spotfire_Dxp_Data_DataSaveSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)