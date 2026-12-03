# DataTableCollectionAdd Method (String, DataSource)

| DataTableCollectionAdd Method (String, DataSource) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create and add a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)from a[DataSource](T_Spotfire_Dxp_Data_DataSource.md).

            Use[CreateFileDataSource(String)](M_Spotfire_Dxp_Data_DataManager_CreateFileDataSource.md)to create

            a[DataSource](T_Spotfire_Dxp_Data_DataSource.md)from a file path.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataTable Add( string dataTableName, DataSource dataSource )
```

##### Parameters
dataTableNameType:SystemStringThe name of the data table.dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The[DataSource](T_Spotfire_Dxp_Data_DataSource.md)to retrieve data from.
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Add Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)