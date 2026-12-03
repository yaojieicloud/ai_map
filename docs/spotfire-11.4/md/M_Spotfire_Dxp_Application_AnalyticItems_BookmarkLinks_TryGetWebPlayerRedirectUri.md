# BookmarkLinksTryGetWebPlayerRedirectUri Method

| BookmarkLinksTryGetWebPlayerRedirectUri Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a uri for a TIBCO Spotfire Web Player Server redirect page of the specified bookmark, which 

            should be accessed through http or https.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetWebPlayerRedirectUri( Bookmark bookmark, LibraryLinksOption option, out Uri uri )
```

##### Parameters
bookmarkType:[Spotfire.Dxp.Application.AnalyticItemsBookmark](T_Spotfire_Dxp_Application_AnalyticItems_Bookmark.md)The bookmark to retrieve the TIBCO Spotfire Web Player Server redirect page uri for.optionType:[Spotfire.Dxp.Framework.LibraryLibraryLinksOption](T_Spotfire_Dxp_Framework_Library_LibraryLinksOption.md)The option for generating the resulting uri.uriType:SystemUriThe TIBCO Spotfire Web Player Server redirect page uri for the specified bookmark.
##### Return Value
Type:BooleanTrue if successfully created a uri for a TIBCO Spotfire Web Player Server redirect page; otherwise false.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifbookmarkoroptionisnull. |

## Remarks

---
UseUri.AbsoluteUrion the resulting uri for a correct string representation if url encoded path are used.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BookmarkLinks Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks.md)[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)