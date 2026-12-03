# NameStringCreateUniqueNameCollection Method

| NameStringCreateUniqueNameCollection Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a collection of unique and normalized name strings 

            from a given set of original names.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static IList<string> CreateUniqueNameCollection( string defaultName, IEnumerable<string> originalNames )
```

##### Parameters
defaultNameType:SystemStringThe name to use for null or empty names.originalNamesType:System.Collections.GenericIEnumerableStringThe original names.
##### Return Value
Type:IListStringA list of normalized and unique name strings.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)