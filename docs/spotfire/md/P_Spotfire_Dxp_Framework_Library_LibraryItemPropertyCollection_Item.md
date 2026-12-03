# LibraryItemPropertyCollectionItem Property

| LibraryItemPropertyCollectionItem Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the property with the specified name.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryItemPropertyCollection Class](T_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)