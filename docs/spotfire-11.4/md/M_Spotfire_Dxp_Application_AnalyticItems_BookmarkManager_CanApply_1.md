# BookmarkManagerCanApply Method (Bookmark, BookmarkComponentFlags)

| BookmarkManagerCanApply Method (Bookmark, BookmarkComponentFlags) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Determines whether the specified components of the bookmark can be fully applied.Namespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BookmarkManager Class](T_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager.md)CanApply Overload[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)