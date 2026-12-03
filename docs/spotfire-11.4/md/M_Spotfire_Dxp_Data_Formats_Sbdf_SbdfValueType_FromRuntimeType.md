# SbdfValueTypeFromRuntimeType Method

| SbdfValueTypeFromRuntimeType Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Constructs a SbdfValueType from aType.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SbdfValueType Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)