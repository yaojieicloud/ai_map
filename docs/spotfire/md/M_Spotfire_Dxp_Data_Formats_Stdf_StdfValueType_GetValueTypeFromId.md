# StdfValueTypeGetValueTypeFromId Method

| StdfValueTypeGetValueTypeFromId Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value type instance for a given type identifier.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static StdfValueType GetValueTypeFromId( StdfValueTypeId typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Data.Formats.StdfStdfValueTypeId](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueTypeId.md)The type identifier.
##### Return Value
Type:[StdfValueType](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)A StdfValueType instance.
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
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)