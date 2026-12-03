# AddColumnsSettings Constructor (DataTable, DataSource, JoinType, Boolean)

| AddColumnsSettings Constructor (DataTable, DataSource, JoinType, Boolean) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)class.

            Settings for adding columns to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)using

            the[AddColumns(DataSource, AddColumnsSettings)](M_Spotfire_Dxp_Data_DataTable_AddColumns.md)method. This method performs an

            automatic match.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public AddColumnsSettings( DataTable table, DataSource dataSource, JoinType joinType, bool treatEmptyValuesAsEqual )
```

##### Parameters
tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table to add the columns to.dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source to retrieve the new

            columns from.joinTypeType:[Spotfire.Dxp.DataJoinType](T_Spotfire_Dxp_Data_JoinType.md)The type of join to perform.treatEmptyValuesAsEqualType:SystemBooleantrueif empty values should be treated as equal when performing the join.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddColumnsSettings Class](T_Spotfire_Dxp_Data_AddColumnsSettings.md)AddColumnsSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)