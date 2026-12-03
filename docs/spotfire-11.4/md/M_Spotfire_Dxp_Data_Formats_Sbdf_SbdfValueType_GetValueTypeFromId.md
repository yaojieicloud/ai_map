# SbdfValueTypeGetValueTypeFromId Method

| SbdfValueTypeGetValueTypeFromId Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value type instance for a given type identifier.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static SbdfValueType GetValueTypeFromId( SbdfValueTypeId typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Data.Formats.SbdfSbdfValueTypeId](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueTypeId.md)The type identifier.
##### Return Value
Type:[SbdfValueType](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType.md)A SbdfValueType instance.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the type identifier is neither simple nor an array. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SbdfValueType Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)