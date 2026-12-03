# DataColumnCollectionFindAll Method (String)

| DataColumnCollectionFindAll Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Find all columns which matches the given search pattern.

            For search syntax see Spotfire user manual.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<DataColumn> FindAll( string searchPattern )
```

##### Parameters
searchPatternType:SystemStringThe search pattern.
##### Return Value
Type:IEnumerable[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The columns which matches the search pattern.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the search expression is not valid. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)FindAll Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)