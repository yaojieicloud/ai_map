# DataValueCollectionGetFormattedValue Method (Int32, IDataFormatter)

| DataValueCollectionGetFormattedValue Method (Int32, IDataFormatter) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the formatted value for a given row.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("For performance reasons use a formatted DataValueCursor instead. See DataValueCursor.CreateFormatted and DataTable.GetRows.")] public abstract string GetFormattedValue( int rowIndex, IDataFormatter formatter )
```

##### Parameters
rowIndexType:SystemInt32A row index.formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter to use.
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
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)GetFormattedValue Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)