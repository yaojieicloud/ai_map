# NameStringCreateUniqueName Method

| NameStringCreateUniqueName Method | Spotfire 15.1 API Reference |
| --- | --- |
Makes a suggested name string unique within a collection

            by appending a suffix. Truncates the suggested name if it is too long

            for a name string, and normalizes the name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static string CreateUniqueName( string suggestedName, IEnumerable<string> takenNames )
```

##### Parameters
suggestedNameType:SystemStringThe suggested name.takenNamesType:System.Collections.GenericIEnumerableStringThe set of names.
##### Return Value
Type:StringA unique name string.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)