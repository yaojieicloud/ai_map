# StdfValueTypeGetValueTypeFromId Method

| StdfValueTypeGetValueTypeFromId Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value type instance for a given type identifier.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfValueType Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)