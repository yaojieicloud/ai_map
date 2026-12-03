# LibraryItemPropertyCollectionItem Property

| LibraryItemPropertyCollectionItem Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the property with the specified name.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryItemPropertyCollection Class](T_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)