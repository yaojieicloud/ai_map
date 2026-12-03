# BookmarkManagerSetPublicVisibility Method

| BookmarkManagerSetPublicVisibility Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the public visibility on the specified bookmark. The specified bookmark is removed and a copy of it, with the new public visibility value, is returned.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Bookmark SetPublicVisibility( Bookmark bookmark, bool isPublic )
```

##### Parameters
bookmarkType:[Spotfire.Dxp.Application.AnalyticItemsBookmark](T_Spotfire_Dxp_Application_AnalyticItems_Bookmark.md)The bookmark to set visibility for.isPublicType:SystemBooleanif set totrue[is public].
##### Return Value
Type:[Bookmark](T_Spotfire_Dxp_Application_AnalyticItems_Bookmark.md)A new bookmark that has replaced the old bookmark.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BookmarkManager Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager.md)[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)