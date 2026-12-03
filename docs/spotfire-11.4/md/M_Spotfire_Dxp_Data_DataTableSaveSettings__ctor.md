# DataTableSaveSettings Constructor

| DataTableSaveSettings Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[DataTableSaveSettings](T_Spotfire_Dxp_Data_DataTableSaveSettings.md)class.

            Creates aDataTableSaveSettingsfor a given[DataTable](T_Spotfire_Dxp_Data_DataTable.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableSaveSettings Class](T_Spotfire_Dxp_Data_DataTableSaveSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)