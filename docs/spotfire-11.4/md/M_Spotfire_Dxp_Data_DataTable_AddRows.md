# DataTableAddRows Method

| DataTableAddRows Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds rows from the columns retrieved from thedataSourceusing the settings in thesettingsparameter. Use[CreateFileDataSource(String)](M_Spotfire_Dxp_Data_DataManager_CreateFileDataSource.md)to create a data

            source from a file path.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ColumnsChangedResult AddRows( DataSource dataSource, AddRowsSettings settings )
```

##### Parameters
dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source to retrieve the new

            columns from.settingsType:[Spotfire.Dxp.DataAddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)The settings to use when adding the rows

            to the current columns.
##### Return Value
Type:[ColumnsChangedResult](T_Spotfire_Dxp_Data_ColumnsChangedResult.md)Information about the changes that occured in the

            table.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)