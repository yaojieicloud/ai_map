# DataValueCollectionGetNumericValue Method

| DataValueCollectionGetNumericValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the numeric (double) value for a given row.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("For performance reasons use a numeric DataValueCursor instead. See DataValueCursor.CreateNumeric and DataTable.GetRows.")] public abstract DataValue<double> GetNumericValue( int rowIndex )
```

##### Parameters
rowIndexType:SystemInt32A row index.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue_1.md)DoubleThe numeric (double) value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the row index is less than zero or greater than or equal to the count. |

## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)