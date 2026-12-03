# BookmarkManagerSetName Method

| BookmarkManagerSetName Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the name on the specified bookmark. The specified bookmark is removed and a copy of it, with the new name, is returned.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Bookmark SetName( Bookmark bookmark, string name )
```

##### Parameters
bookmarkType:[Spotfire.Dxp.Application.AnalyticItemsBookmark](T_Spotfire_Dxp_Application_AnalyticItems_Bookmark.md)The bookmark to be renamed.nameType:SystemStringThe new bookmark name.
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