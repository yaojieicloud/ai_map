# DataTableCollectionItem Property (String)

| DataTableCollectionItem Property (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the table with the given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)