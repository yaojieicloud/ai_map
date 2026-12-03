# DataValueCollectionGetFormattedValue Method (Int32)

| DataValueCollectionGetFormattedValue Method (Int32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the formatted value for a given row using the default formatter.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)GetFormattedValue Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)