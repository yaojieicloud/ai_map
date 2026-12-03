# BookmarkManagerCanApply Method (Bookmark, BookmarkComponentFlags)

| BookmarkManagerCanApply Method (Bookmark, BookmarkComponentFlags) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Determines whether the specified components of the bookmark can be fully applied.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool CanApply( Bookmark bookmark, BookmarkComponentFlags components )
```

##### Parameters
bookmarkType:[Spotfire.Dxp.Application.AnalyticItemsBookmark](T_Spotfire_Dxp_Application_AnalyticItems_Bookmark.md)The bookmark.componentsType:[Spotfire.Dxp.ApplicationBookmarkComponentFlags](T_Spotfire_Dxp_Application_BookmarkComponentFlags.md)The components to check if they can be applied.
##### Return Value
Type:BooleanTrueif the specified components of the bookmark can be applied; otherwiseFalse.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BookmarkManager Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager.md)CanApply Overload[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)