# AddRowsSettings Constructor (DataTable, DataSource, String, String)

| AddRowsSettings Constructor (DataTable, DataSource, String, String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)class.

            Settings for adding rows to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)using

            the[AddRows(DataSource, AddRowsSettings)](M_Spotfire_Dxp_Data_DataTable_AddRows.md)method. This Constructor performs

            an automatic match, no columns are ignored.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public AddRowsSettings( DataTable table, DataSource dataSource, string rowSourceColumn, string newRowSourceValue )
```

##### Parameters
tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table to add the rows to.dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source to retrieve the

            new rows from.rowSourceColumnType:SystemStringThe column in the table that

            should be used to indicate the source of the row. This column must

            be of the String DataType and not be mapped.newRowSourceValueType:SystemStringThe value that new elements in the

            row source column should get.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)AddRowsSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)