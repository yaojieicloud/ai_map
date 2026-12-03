# DataSourceItemPathCreateTable Method

| DataSourceItemPathCreateTable Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a path to a table.Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSourceItemPath Class](T_Spotfire_Dxp_Data_InformationModel_DataSourceItemPath.md)[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)