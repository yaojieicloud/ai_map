# DataColumnCollectionFindAll Method (String)

| DataColumnCollectionFindAll Method (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Find all columns which matches the given search pattern.

            For search syntax see TIBCO Spotfire user manual.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)FindAll Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)