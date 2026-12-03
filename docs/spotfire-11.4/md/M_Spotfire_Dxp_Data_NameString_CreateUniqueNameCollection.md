# NameStringCreateUniqueNameCollection Method

| NameStringCreateUniqueNameCollection Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a collection of unique and normalized name strings 

            from a given set of original names.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)