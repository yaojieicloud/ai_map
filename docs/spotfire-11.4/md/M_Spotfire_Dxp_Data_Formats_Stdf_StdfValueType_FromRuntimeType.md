# StdfValueTypeFromRuntimeType Method

| StdfValueTypeFromRuntimeType Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Constructs a StdfValueType from aType.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)