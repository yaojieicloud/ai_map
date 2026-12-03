# DataSourceItemPathCreateTable Method

| DataSourceItemPathCreateTable Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a path to a table.Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataSourceItemPath CreateTable( string catalog, string schema, string table )
```

##### Parameters
catalogType:SystemStringThe name of the catalog. Null or empty if it does not exist.schemaType:SystemStringThe name of the schema. Null or empty if it does not exist.tableType:SystemStringThe name of the table.
##### Return Value
Type:[DataSourceItemPath](T_Spotfire_Dxp_Data_InformationModel_DataSourceItemPath.md)The newly created path.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Iftableis null or empty. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataSourceItemPath Class](T_Spotfire_Dxp_Data_InformationModel_DataSourceItemPath.md)[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)