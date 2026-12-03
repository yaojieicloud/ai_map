# BookmarkCollectionAddNew Method (String, BookmarkComponentFlags)

| BookmarkCollectionAddNew Method (String, BookmarkComponentFlags) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Adds a new bookmark with the specified components.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use AnalyticItems.BookmarkManager.AddNew instead.")] public Bookmark AddNew( string title, BookmarkComponentFlags componentFlags )
```

##### Parameters
titleType:SystemStringThe bookmark title.componentFlagsType:[Spotfire.Dxp.ApplicationBookmarkComponentFlags](T_Spotfire_Dxp_Application_BookmarkComponentFlags.md)Any combination of[BookmarkComponentFlags](T_Spotfire_Dxp_Application_BookmarkComponentFlags.md),

            specifying the components to use when capturing the bookmark.
##### Return Value
Type:[Bookmark](T_Spotfire_Dxp_Application_Bookmark.md)The new bookmark.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[BookmarkCollection Class](T_Spotfire_Dxp_Application_BookmarkCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)