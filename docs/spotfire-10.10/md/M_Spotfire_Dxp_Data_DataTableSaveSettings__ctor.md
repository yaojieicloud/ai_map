# DataTableSaveSettings Constructor

| DataTableSaveSettings Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[DataTableSaveSettings](T_Spotfire_Dxp_Data_DataTableSaveSettings.md)class.

            Creates aDataTableSaveSettingsfor a given[DataTable](T_Spotfire_Dxp_Data_DataTable.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableSaveSettings Class](T_Spotfire_Dxp_Data_DataTableSaveSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)