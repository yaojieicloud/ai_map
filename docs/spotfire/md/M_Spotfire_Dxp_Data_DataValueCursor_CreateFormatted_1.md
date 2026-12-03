# DataValueCursorCreateFormatted Method (IDataColumn, IDataFormatter)

| DataValueCursorCreateFormatted Method (IDataColumn, IDataFormatter) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a value cursor for the formatted values of a given column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataValueCursor<string> CreateFormatted( IDataColumn column, IDataFormatter formatter )
```

##### Parameters
columnType:[Spotfire.Dxp.DataIDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)The column.formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter to use. Note that this is useless if column is a hierarchy since

            the individual level formatters are used then.
##### Return Value
Type:[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)StringA value cursor.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)CreateFormatted Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)