# DataColumnCollectionFindAll Method (String)

| DataColumnCollectionFindAll Method (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Find all columns which matches the given search pattern.

            For search syntax see TIBCO Spotfire user manual.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)FindAll Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)