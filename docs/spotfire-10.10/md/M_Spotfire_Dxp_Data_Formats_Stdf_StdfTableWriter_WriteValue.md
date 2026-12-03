# StdfTableWriterWriteValue Method

| StdfTableWriterWriteValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a value to the table. Values are added in a row-based manner, round-robin.

            For each row values must be provided for all columns.

            A null argument is interpreted as a null/missing value.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)