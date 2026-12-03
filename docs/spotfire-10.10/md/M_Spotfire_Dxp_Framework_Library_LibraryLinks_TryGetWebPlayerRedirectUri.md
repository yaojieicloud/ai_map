# LibraryLinksTryGetWebPlayerRedirectUri Method

| LibraryLinksTryGetWebPlayerRedirectUri Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a uri for a TIBCO Spotfire Web Player Server redirect page of the specified library item, which 

            should be accessed through http or https.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetWebPlayerRedirectUri( LibraryItem item, LibraryLinksOption option, out Uri uri )
```

##### Parameters
itemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item to retrieve the TIBCO Spotfire Web Player Server redirect page uri for.optionType:[Spotfire.Dxp.Framework.LibraryLibraryLinksOption](T_Spotfire_Dxp_Framework_Library_LibraryLinksOption.md)The option for generating the resulting uri.uriType:SystemUriThe TIBCO Spotfire Web Player Server redirect page uri for the specified library item.
##### Return Value
Type:BooleanTrue if successfully created a uri for a TIBCO Spotfire Web Player Server redirect page; otherwise false.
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryLinks Class](T_Spotfire_Dxp_Framework_Library_LibraryLinks.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)