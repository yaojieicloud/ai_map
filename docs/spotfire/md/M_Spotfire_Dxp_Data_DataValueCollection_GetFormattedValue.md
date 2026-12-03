# DataValueCollectionGetFormattedValue Method (Int32)

| DataValueCollectionGetFormattedValue Method (Int32) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the formatted value for a given row using the default formatter.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("For performance reasons use a formatted DataValueCursor instead. See DataValueCursor.CreateFormatted and DataTable.GetRows.")] public string GetFormattedValue( int rowIndex )
```

##### Parameters
rowIndexType:SystemInt32A row index.
##### Return Value
Type:StringThe formatted value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the row index is less than zero or greater than or equal to the count. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)GetFormattedValue Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)