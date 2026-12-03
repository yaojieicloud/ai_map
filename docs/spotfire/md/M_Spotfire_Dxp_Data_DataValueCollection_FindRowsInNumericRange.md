# DataValueCollectionFindRowsInNumericRange Method

| DataValueCollectionFindRowsInNumericRange Method | Spotfire 15.1 API Reference |
| --- | --- |
Finds all rows with values in a given numeric range.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)