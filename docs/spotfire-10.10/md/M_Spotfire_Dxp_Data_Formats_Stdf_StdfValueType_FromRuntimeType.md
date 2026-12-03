# StdfValueTypeFromRuntimeType Method

| StdfValueTypeFromRuntimeType Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Constructs a StdfValueType from aType.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static StdfValueType FromRuntimeType( Type type )
```

##### Parameters
typeType:SystemTypeThe type object.
##### Return Value
Type:[StdfValueType](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)A corresponding StdfValueType instance.
## Remarks

---
An StdfValueType with[UnknownType](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueTypeId.md)is returned for unknown types.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)