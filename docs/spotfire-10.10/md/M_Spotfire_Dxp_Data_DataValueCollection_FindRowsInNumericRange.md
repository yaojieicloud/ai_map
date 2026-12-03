# DataValueCollectionFindRowsInNumericRange Method

| DataValueCollectionFindRowsInNumericRange Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds all rows with values in a given numeric range.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract IndexSet FindRowsInNumericRange( Range range, bool includeEmpty )
```

##### Parameters
rangeType:[Spotfire.Dxp.DataRange](T_Spotfire_Dxp_Data_Range.md)A numeric[Range](T_Spotfire_Dxp_Data_Range.md).includeEmptyType:SystemBooleanIf true, include invalid values; otherwise, do not.
##### Return Value
Type:[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The indexes of the found rows, as an[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)