# LibraryLinksTryGetWebPlayerRedirectUri Method

| LibraryLinksTryGetWebPlayerRedirectUri Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a uri for a Spotfire Web Player Server redirect page of the specified library item, which 

            should be accessed through http or https.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetWebPlayerRedirectUri( LibraryItem item, LibraryLinksOption option, out Uri uri )
```

##### Parameters
itemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item to retrieve the Spotfire Web Player Server redirect page uri for.optionType:[Spotfire.Dxp.Framework.LibraryLibraryLinksOption](T_Spotfire_Dxp_Framework_Library_LibraryLinksOption.md)The option for generating the resulting uri.uriType:SystemUriThe Spotfire Web Player Server redirect page uri for the specified library item.
##### Return Value
Type:BooleanTrue if successfully created a uri for a Spotfire Web Player Server redirect page; otherwise false.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifitemoroptionisnull. |

## Remarks

---
UseUri.AbsoluteUrion the resulting uri for a correct string representation if[Path](P_Spotfire_Dxp_Framework_Library_LibraryLinksOption_Path.md)is used.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryLinks Class](T_Spotfire_Dxp_Framework_Library_LibraryLinks.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)