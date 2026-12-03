# StdfTableWriterWriteValue Method

| StdfTableWriterWriteValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a value to the table. Values are added in a row-based manner, round-robin.

            For each row values must be provided for all columns.

            A null argument is interpreted as a null/missing value.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void WriteValue( Object value )
```

##### Parameters
valueType:SystemObjectThe new value. The object's type has to match the current column.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | if the value does not match the type of the column. |
| InvalidOperationException | if there are no columns in the table. |
| InvalidOperationException | if too many values have been written on the same row. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)