# StdfValueTypeFormatValue Method

| StdfValueTypeFormatValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Returns the STDF string encoding of a given value.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string FormatValue( Object value )
```

##### Parameters
valueType:SystemObjectThe value to be formatted.
##### Return Value
Type:StringA formatted string, not including the terminating semicolon.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | if the value type does not support formatting, e.g., if it's an UnknownType. |
| ArgumentException | if the value is not of the expected type. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)