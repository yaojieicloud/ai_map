# StdfValueTypeFormattingDelegate Delegate

| StdfValueTypeFormattingDelegate Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Delegate that represents a value formatting method.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public delegate string FormattingDelegate( Object value )
```

##### Parameters
valueType:SystemObjectAn object to be formatted.
##### Return Value
Type:StringA formatted value string.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidCastException | if the object is not of the expected type. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)