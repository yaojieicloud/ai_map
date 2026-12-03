# DataTableCollectionItem Property (String)

| DataTableCollectionItem Property (String) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the table with the given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)