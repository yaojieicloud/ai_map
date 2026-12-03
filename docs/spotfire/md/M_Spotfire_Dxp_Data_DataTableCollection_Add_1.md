# DataTableCollectionAdd Method (String, DataSource, Boolean)

| DataTableCollectionAdd Method (String, DataSource, Boolean) | Spotfire 15.1 API Reference |
| --- | --- |
Create and add a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)from a[DataSource](T_Spotfire_Dxp_Data_DataSource.md).

            Use[CreateFileDataSource(String)](M_Spotfire_Dxp_Data_DataManager_CreateFileDataSource.md)to create

            a[DataSource](T_Spotfire_Dxp_Data_DataSource.md)from a file path.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataTable Add( string dataTableName, DataSource dataSource, bool autoCreateFilters )
```

##### Parameters
dataTableNameType:SystemStringThe name of the data table.dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The[DataSource](T_Spotfire_Dxp_Data_DataSource.md)to retrieve data from.autoCreateFiltersType:SystemBooleanIf set totruefilters are automatically created for all columns in the newly created data table.

            If set tofalsefilters may be added manually when needed.
##### Return Value
Type:[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Throw if thedataTableNameis not a valid name. |
| ArgumentException | Thrown if a data table with the given name already exists in the collection. |
| ArgumentException | Thrown when thedataSourceis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Add Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)