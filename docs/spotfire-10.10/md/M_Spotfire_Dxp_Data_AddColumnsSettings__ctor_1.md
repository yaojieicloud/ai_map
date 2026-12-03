# AddColumnsSettings Constructor (DataTable, DataSource, JoinType, Boolean)

| AddColumnsSettings Constructor (DataTable, DataSource, JoinType, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)class.

            Settings for adding columns to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)using

            the[AddColumns(DataSource, AddColumnsSettings)](M_Spotfire_Dxp_Data_DataTable_AddColumns.md)method. This method performs an

            automatic match.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddColumnsSettings Class](T_Spotfire_Dxp_Data_AddColumnsSettings.md)AddColumnsSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)