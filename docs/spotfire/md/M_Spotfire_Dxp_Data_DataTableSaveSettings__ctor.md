# DataTableSaveSettings Constructor

| DataTableSaveSettings Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[DataTableSaveSettings](T_Spotfire_Dxp_Data_DataTableSaveSettings.md)class.

            Creates aDataTableSaveSettingsfor a given[DataTable](T_Spotfire_Dxp_Data_DataTable.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataTableSaveSettings( DataTable table, bool useLinkedData, bool reuseSettingsWithoutPrompting )
```

##### Parameters
tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table.useLinkedDataType:SystemBooleanTrue if the table should be saved in linked mode is applicable.reuseSettingsWithoutPromptingType:SystemBooleanTrue if prompting should not be performed when loading linked data.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableSaveSettings Class](T_Spotfire_Dxp_Data_DataTableSaveSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)