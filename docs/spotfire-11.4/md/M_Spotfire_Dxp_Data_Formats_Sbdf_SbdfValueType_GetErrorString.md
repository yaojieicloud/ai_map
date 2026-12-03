# SbdfValueTypeGetErrorString Method

| SbdfValueTypeGetErrorString Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the error string from the error value held invalue.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
[SbdfValueType Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)