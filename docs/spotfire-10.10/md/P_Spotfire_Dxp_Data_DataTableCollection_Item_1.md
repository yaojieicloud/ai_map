# DataTableCollectionItem Property (String)

| DataTableCollectionItem Property (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the table with the given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataTable this[ string name ] { get; }
```

##### Parameters
nameType:SystemStringThe name of the table.
##### Return Value
Type:[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The table with the given name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the table with the name does not exist in the collection. |
| ArgumentException | Thrown if the name is null or the empty string. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)