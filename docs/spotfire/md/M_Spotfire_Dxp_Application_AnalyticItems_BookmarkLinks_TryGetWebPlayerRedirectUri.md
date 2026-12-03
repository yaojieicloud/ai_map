# BookmarkLinksTryGetWebPlayerRedirectUri Method

| BookmarkLinksTryGetWebPlayerRedirectUri Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a uri for a Spotfire Web Player Server redirect page of the specified bookmark, which 

            should be accessed through http or https.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetWebPlayerRedirectUri( Bookmark bookmark, LibraryLinksOption option, out Uri uri )
```

##### Parameters
bookmarkType:[Spotfire.Dxp.Application.AnalyticItemsBookmark](T_Spotfire_Dxp_Application_AnalyticItems_Bookmark.md)The bookmark to retrieve the Spotfire Web Player Server redirect page uri for.optionType:[Spotfire.Dxp.Framework.LibraryLibraryLinksOption](T_Spotfire_Dxp_Framework_Library_LibraryLinksOption.md)The option for generating the resulting uri.uriType:SystemUriThe Spotfire Web Player Server redirect page uri for the specified bookmark.
##### Return Value
Type:BooleanTrue if successfully created a uri for a Spotfire Web Player Server redirect page; otherwise false.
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BookmarkLinks Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks.md)[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)