# DataTableDataSource Constructor (DataTable, DataSelection)

| DataTableDataSource Constructor (DataTable, DataSelection) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[DataTableDataSource](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataTableDataSource( DataTable dataTable, DataSelection dataSelection )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to use as source.dataSelectionType:[Spotfire.Dxp.DataDataSelection](T_Spotfire_Dxp_Data_DataSelection.md)The data selection to limit the rows by.
## Remarks

---
IfdataSelectionis notnullthis[DataSource](T_Spotfire_Dxp_Data_DataSource.md)will not be linkable.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableDataSource Class](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md)DataTableDataSource Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)