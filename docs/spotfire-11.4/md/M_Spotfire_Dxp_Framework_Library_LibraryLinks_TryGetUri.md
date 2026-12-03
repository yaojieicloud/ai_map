# LibraryLinksTryGetUri Method

| LibraryLinksTryGetUri Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a uri for a TIBCO Spotfire analysis of the specified library item. 

            The uri returned uses the TIBCOSpotfire protocol.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetUri( LibraryItem item, LibraryLinksOption option, out Uri uri )
```

##### Parameters
itemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item to retrieve the TIBCO Spotfire analysis uri for.optionType:[Spotfire.Dxp.Framework.LibraryLibraryLinksOption](T_Spotfire_Dxp_Framework_Library_LibraryLinksOption.md)The option for generating the resulting uri.uriType:SystemUriThe TIBCO Spotfire analysis uri for the specified library item.
##### Return Value
Type:BooleanTrue if successfully created a uri for a TIBCO Spotfire analysis; otherwise false.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifitemoroptionisnull. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryLinks Class](T_Spotfire_Dxp_Framework_Library_LibraryLinks.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)