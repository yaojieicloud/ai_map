# DataColumnCollectionItem Property (String)

| DataColumnCollectionItem Property (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get a column with the given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataColumn this[ string name ] { get; }
```

##### Parameters
nameType:SystemStringThe name of the column to retrieve.
##### Return Value
Type:[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The column with the given name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the column requested does not exist. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)