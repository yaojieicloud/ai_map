# LibraryItemPropertyCollectionItem Property

| LibraryItemPropertyCollectionItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the property with the specified name.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public LibraryItemProperty this[ string name ] { get; }
```

##### Parameters
nameType:SystemStringThe name of the property to get.
##### Return Value
Type:[LibraryItemProperty](T_Spotfire_Dxp_Framework_Library_LibraryItemProperty.md)The property with the specified name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If no property with the specified name exists. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryItemPropertyCollection Class](T_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)