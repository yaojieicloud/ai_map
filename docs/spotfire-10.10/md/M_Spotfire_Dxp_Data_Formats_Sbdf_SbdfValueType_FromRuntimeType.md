# SbdfValueTypeFromRuntimeType Method

| SbdfValueTypeFromRuntimeType Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Constructs a SbdfValueType from aType.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static SbdfValueType FromRuntimeType( Type type )
```

##### Parameters
typeType:SystemTypeThe type object.
##### Return Value
Type:[SbdfValueType](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType.md)A corresponding SbdfValueType instance.
## Remarks

---
An SbdfValueType with[UnknownType](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueTypeId.md)is returned for unknown types.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SbdfValueType Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)