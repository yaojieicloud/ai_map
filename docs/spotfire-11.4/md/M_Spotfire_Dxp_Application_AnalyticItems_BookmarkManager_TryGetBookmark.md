# BookmarkManagerTryGetBookmark Method

| BookmarkManagerTryGetBookmark Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the bookmark specified by id.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetBookmark( Guid id, out Bookmark bookmark )
```

##### Parameters
idType:SystemGuidThe id of the bookmark to get.bookmarkType:[Spotfire.Dxp.Application.AnalyticItemsBookmark](T_Spotfire_Dxp_Application_AnalyticItems_Bookmark.md)A reference to the bookmark, if it exist.
##### Return Value
Type:BooleanTrueif the bookmark exists and was retrieved; otherwiseFalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BookmarkManager Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager.md)[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)