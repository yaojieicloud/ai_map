# DataValueCursorCreateFormatted Method (IDataColumn, IDataFormatter)

| DataValueCursorCreateFormatted Method (IDataColumn, IDataFormatter) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a value cursor for the formatted values of a given column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)CreateFormatted Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)