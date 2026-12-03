# DataTableDataSource Constructor (DataTable, DataSelection)

| DataTableDataSource Constructor (DataTable, DataSelection) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[DataTableDataSource](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableDataSource Class](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md)DataTableDataSource Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)