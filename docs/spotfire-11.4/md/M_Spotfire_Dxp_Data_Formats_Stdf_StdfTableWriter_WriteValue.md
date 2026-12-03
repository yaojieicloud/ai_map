# StdfTableWriterWriteValue Method

| StdfTableWriterWriteValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a value to the table. Values are added in a row-based manner, round-robin.

            For each row values must be provided for all columns.

            A null argument is interpreted as a null/missing value.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)