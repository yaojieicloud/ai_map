# SbdfValueTypeGetValueTypeFromId Method

| SbdfValueTypeGetValueTypeFromId Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value type instance for a given type identifier.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SbdfValueType Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)