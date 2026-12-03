# NameStringAreEquivalentNameStrings Method

| NameStringAreEquivalentNameStrings Method | Spotfire 15.1 API Reference |
| --- | --- |
Tests if two unnormalized strings represent the same name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static bool AreEquivalentNameStrings( string s1, string s2 )
```

##### Parameters
s1Type:SystemStringThe first string.s2Type:SystemStringThe second string.
##### Return Value
Type:BooleanTrue if the strings are equivalent.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If one of the arguments cannot be converted to a normalized name string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)