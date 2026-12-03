# BookmarkManagerTryGetBookmark Method

| BookmarkManagerTryGetBookmark Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the bookmark specified by id.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BookmarkManager Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager.md)[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)