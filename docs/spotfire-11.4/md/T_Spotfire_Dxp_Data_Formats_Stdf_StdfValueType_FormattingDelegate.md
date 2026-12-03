# StdfValueTypeFormattingDelegate Delegate

| StdfValueTypeFormattingDelegate Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Delegate that represents a value formatting method.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)