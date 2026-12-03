# BookmarkManagerSetName Method

| BookmarkManagerSetName Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the name on the specified bookmark. The specified bookmark is removed and a copy of it, with the new name, is returned.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BookmarkManager Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager.md)[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)