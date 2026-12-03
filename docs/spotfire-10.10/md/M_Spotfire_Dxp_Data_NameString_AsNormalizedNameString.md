# NameStringAsNormalizedNameString Method

| NameStringAsNormalizedNameString Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Normalizes a name string by trimming at both ends

            and converting to Unicode normal form C.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static string AsNormalizedNameString( string name )
```

##### Parameters
nameType:SystemStringThe string to be normalized.
##### Return Value
Type:StringThe normalized string.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the string is too long or null or contains only white space. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)