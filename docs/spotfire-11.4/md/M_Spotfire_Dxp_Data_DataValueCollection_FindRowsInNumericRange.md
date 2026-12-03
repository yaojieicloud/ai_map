# DataValueCollectionFindRowsInNumericRange Method

| DataValueCollectionFindRowsInNumericRange Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds all rows with values in a given numeric range.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)