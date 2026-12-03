# NameStringIsValidUniqueName Method

| NameStringIsValidUniqueName Method | Spotfire 15.1 API Reference |
| --- | --- |
Checks if an input string can be used as a name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static bool IsValidUniqueName( string suggestedName, IEnumerable<string> takenNames )
```

##### Parameters
suggestedNameType:SystemStringThe suggested name.takenNamesType:System.Collections.GenericIEnumerableStringThe set of taken names.
##### Return Value
Type:BooleanTrue if okay.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)