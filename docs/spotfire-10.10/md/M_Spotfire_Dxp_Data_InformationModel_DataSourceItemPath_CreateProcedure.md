# DataSourceItemPathCreateProcedure Method

| DataSourceItemPathCreateProcedure Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a path to a procedure.Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataSourceItemPath CreateProcedure( string catalog, string schema, string procedure )
```

##### Parameters
catalogType:SystemStringThe name of the catalog. Null or empty if it does not exist.schemaType:SystemStringThe name of the schema. Null or empty if it does not exist.procedureType:SystemStringThe name of the procedure.
##### Return Value
Type:[DataSourceItemPath](T_Spotfire_Dxp_Data_InformationModel_DataSourceItemPath.md)The newly created path.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Ifprocedureis null or empty. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSourceItemPath Class](T_Spotfire_Dxp_Data_InformationModel_DataSourceItemPath.md)[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)