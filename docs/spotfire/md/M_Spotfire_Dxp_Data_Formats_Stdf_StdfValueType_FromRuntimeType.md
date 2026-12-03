# StdfValueTypeFromRuntimeType Method

| StdfValueTypeFromRuntimeType Method | Spotfire 15.1 API Reference |
| --- | --- |
Constructs a StdfValueType from aType.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)