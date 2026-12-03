# StdfValueTypeGetErrorString Method

| StdfValueTypeGetErrorString Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the error string from the error value held invalue.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)