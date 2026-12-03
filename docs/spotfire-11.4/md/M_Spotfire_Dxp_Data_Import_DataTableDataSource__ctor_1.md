# DataTableDataSource Constructor (DataTable, DataSelection)

| DataTableDataSource Constructor (DataTable, DataSelection) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[DataTableDataSource](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableDataSource Class](T_Spotfire_Dxp_Data_Import_DataTableDataSource.md)DataTableDataSource Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)