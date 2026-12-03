# StdfValueTypeGetErrorString Method

| StdfValueTypeGetErrorString Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the error string from the error value held invalue.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string GetErrorString( Object value )
```

##### Parameters
valueType:SystemObjectThe error value.
##### Return Value
Type:StringThe error string.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | ifvaluedoesn't represent an error value. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)