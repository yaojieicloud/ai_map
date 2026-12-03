# StdfValueTypeTryParseValue Method

| StdfValueTypeTryParseValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to create a value of this type from a text string.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryParseValue( string s, out Object value )
```

##### Parameters
sType:SystemStringThe text string.valueType:SystemObjectThe parsed value.
##### Return Value
Type:BooleanTrue if the value was successfully parsed; otherwise, false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)