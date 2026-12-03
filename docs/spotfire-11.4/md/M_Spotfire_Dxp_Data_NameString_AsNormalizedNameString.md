# NameStringAsNormalizedNameString Method

| NameStringAsNormalizedNameString Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Normalizes a name string by trimming at both ends

            and converting to Unicode normal form C.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)