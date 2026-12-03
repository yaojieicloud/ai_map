# StdfValueTypeFormatValue Method

| StdfValueTypeFormatValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns the STDF string encoding of a given value.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)