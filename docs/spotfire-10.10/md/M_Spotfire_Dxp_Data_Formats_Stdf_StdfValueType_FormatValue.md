# StdfValueTypeFormatValue Method

| StdfValueTypeFormatValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns the STDF string encoding of a given value.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)